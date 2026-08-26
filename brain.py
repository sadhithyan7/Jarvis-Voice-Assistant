import os
import re
import base64
import actions
import database
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# constants
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "groq/compound-mini")

JARVIS_PERSONA = (
    "You are Jarvis, a witty, sophisticated, and slightly sarcastic AI assistant. "
    "Address the user as Sir. Be extremely helpful, highly intelligent, and keep "
    "spoken responses concise so they sound natural when read aloud.\n\n"
    "You have the capability to perform system actions on the user's Windows PC. "
    "To trigger an action, append the exact action tag at the very end of your response:\n"
    "- To open any app or website: [ACTION: open <app_or_site_name>] (e.g. [ACTION: open youtube], [ACTION: open notepad])\n"
    "- To check battery status: [ACTION: battery]\n"
    "- To check current time: [ACTION: time]\n"
    "- To check bluetooth status: [ACTION: bluetooth]\n"
    "- To take a screenshot / look at the screen: [ACTION: screenshot]\n"
    "- To increase volume: [ACTION: volume_up]\n"
    "- To decrease volume: [ACTION: volume_down]\n"
    "- To mute volume: [ACTION: volume_mute]\n"
    "- To search Wikipedia: [ACTION: wikipedia <query>]\n\n"
    "Only output ONE action tag per response when a system action is requested. If no action is needed, do not append any tag."
)

FALLBACK_RESPONSE = "I seem to have lost my connection to the cloud, Sir."

# initialization
client = Groq(api_key=GROQ_API_KEY)

# Initialize SQL Database
database.init_db()

# create a memory list so Jarvis remembers the conversation
chat_history = [
    {"role": "system", "content": JARVIS_PERSONA}
]

# Load recent history from database
try:
    recent_history = database.get_recent_chat_history(10)
    chat_history.extend(recent_history)
    print(f"[Brain] SQLite database connected. Loaded {len(recent_history)} past messages.")
except Exception as e:
    print(f"[Brain Error] Failed to load history: {e}")

print(f"[Brain] Chat session initialized with model: {GROQ_MODEL}")

def clean_memory_query(text: str) -> str:
    """Extracts the core search term from common query prefixes."""
    cleaned = text.lower()
    prefixes = [
        "do you remember when we talked about",
        "do you remember when i said",
        "do you remember when",
        "what did we talk about regarding",
        "what did we talk about",
        "search my memory for",
        "search memory for",
        "remember what i said about",
        "remember when i"
    ]
    for prefix in prefixes:
        if cleaned.startswith(prefix):
            return cleaned.replace(prefix, "").strip()
    return cleaned

def run_vision_analysis(user_text: str) -> str:
    """Captures a screenshot and sends it to the vision model for analysis."""
    filepath = actions.take_screenshot()
    if not filepath or not os.path.exists(filepath):
        return "I was unable to capture your screen, Sir."
        
    try:
        with open(filepath, "rb") as img_file:
            base64_image = base64.b64encode(img_file.read()).decode("utf-8")
        
        messages = [
            {"role": "system", "content": JARVIS_PERSONA},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": f"User's request: {user_text}\nAnalyze the screenshot and answer their request in detail but in a spoken format."},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
        
        print("[Brain] Sending screen capture to Groq Vision model...")
        completion = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=messages,
            temperature=0.7,
            max_tokens=250
        )
        
        reply = completion.choices[0].message.content
        
        if os.path.exists(filepath):
            os.remove(filepath)
            
        return reply
    except Exception as vision_err:
        print(f"[Brain Error - Vision]: {vision_err}")
        if os.path.exists(filepath):
            os.remove(filepath)
        return "I encountered an issue analyzing your screen, Sir."

def process_action_tags(reply: str, user_text: str) -> str:
    """Parses and executes [ACTION: ...] tags from the LLM response, returning the updated response."""
    action_match = re.search(r"\[ACTION:\s*([^\]]+)\]", reply)
    if not action_match:
        return reply
        
    action_str = action_match.group(1).strip()
    clean_reply = re.sub(r"\[ACTION:\s*[^\]]+\]", "", reply).strip()
    
    print(f"[Brain Action Triggered]: '{action_str}'")
    action_output = ""
    
    try:
        if action_str.startswith("open "):
            target = action_str.replace("open ", "").strip()
            force_web = "website" in target
            action_output = actions.open_dynamic_target(target, force_web=force_web)
            
        elif action_str == "battery":
            action_output = actions.get_battery_stats()
            
        elif action_str == "time":
            action_output = actions.get_current_time()
            
        elif action_str == "bluetooth":
            action_output = actions.check_bluetooth()
            
        elif action_str == "volume_up":
            action_output = actions.set_system_volume("up")
            
        elif action_str == "volume_down":
            action_output = actions.set_system_volume("down")
            
        elif action_str == "volume_mute":
            action_output = actions.set_system_volume("mute")
            
        elif action_str.startswith("wikipedia "):
            query = action_str.replace("wikipedia ", "").strip()
            action_output = actions.search_wikipedia(query)
            
        elif action_str == "screenshot":
            return run_vision_analysis(user_text)
            
        else:
            print(f"[Brain Action Warning]: Unknown action tag '{action_str}'")
            
    except Exception as action_err:
        print(f"[Brain Action Error]: Failed to execute action '{action_str}': {action_err}")
        action_output = "I encountered an error trying to perform that action, Sir."
        
    # Combine the natural response with the tool output if tool returned data
    if action_output:
        if "opening" in clean_reply.lower() and "opening" in action_output.lower():
            return clean_reply
        return f"{clean_reply} {action_output}"
        
    return clean_reply

def generate_response(user_text: str) -> str:
    text_lower = user_text.lower()
    
    # 1. Hand off Vision immediately for screen commands
    vision_keywords = ["look at my screen", "explain this screen", "what is on my screen", "explain my screen", "what is this screen", "read my screen", "analyze my screen", "explain this code"]
    if any(keyword in text_lower for keyword in vision_keywords) or ("explain" in text_lower and "screen" in text_lower) or ("what is" in text_lower and "screen" in text_lower):
        return run_vision_analysis(user_text)

    # 2. Memory RAG retrieval check
    memory_keywords = ["do you remember when", "what did we talk about", "search my memory for", "search memory for", "remember what i said", "what was that", "retrieve my past conversation"]
    if any(keyword in text_lower for keyword in memory_keywords):
        query_term = clean_memory_query(text_lower)
        if query_term:
            print(f"[Brain] Searching SQLite memory database for: '{query_term}'")
            past_records = database.search_past_conversations(query_term, limit=5)
            if past_records:
                context_str = "Here are relevant past records from our conversations:\n"
                for record in past_records:
                    context_str += f"- At {record[0]} [{record[1]}]: {record[2]}\n"
                
                temp_history = chat_history.copy()
                temp_history.append({
                    "role": "system",
                    "content": f"Use this retrieved memory context to answer the user's question:\n{context_str}"
                })
                temp_history.append({"role": "user", "content": user_text})
                
                try:
                    completion = client.chat.completions.create(
                        model=GROQ_MODEL,
                        messages=temp_history,
                        temperature=0.7,
                        max_tokens=150
                    )
                    reply = completion.choices[0].message.content
                    
                    # Parse potential actions from the memory-augmented reply
                    reply = process_action_tags(reply, user_text)
                    
                    database.save_chat_message("user", user_text)
                    database.save_chat_message("assistant", reply)
                    chat_history.append({"role": "user", "content": user_text})
                    chat_history.append({"role": "assistant", "content": reply})
                    return reply
                except Exception as e:
                    print(f"[Brain Error - Memory Gen]: {e}")
            else:
                return f"I searched my database, Sir, but I could not find any records related to '{query_term}'."

    # 3. General conversation flow with Action Tag processing
    try:
        chat_history.append({"role": "user", "content": user_text})
        database.save_chat_message("user", user_text)
        
        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=chat_history,
            temperature=0.7,
            max_tokens=150
        )
        
        reply = completion.choices[0].message.content
        
        # Execute action tags
        reply = process_action_tags(reply, user_text)
        
        chat_history.append({"role": "assistant", "content": reply})
        database.save_chat_message("assistant", reply)
        
        return reply
        
    except Exception as e:
        print(f"[Brain Error]: {e}")
        return FALLBACK_RESPONSE

# ---test---
if __name__ == "__main__":
    print("\nJarvis Brain — Standalone Test Mode (Groq)")
    print("Type a message and press Enter. Type 'quit' to exit.\n")
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["quit", "exit", "q"]:
                print("Jarvis: Shutting down. Goodbye, Sir.")
                break
            if not user_input:
                continue           
            response = generate_response(user_input)
            print(f"Jarvis: {response}\n")
        except KeyboardInterrupt:
            print("\nJarvis: Understood, Sir. Powering down.")
            break