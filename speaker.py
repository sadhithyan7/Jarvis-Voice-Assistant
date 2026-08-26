# speaker.py
# Phase 3 — The Mouth (Upgraded to Edge-TTS)
import os
import time
import asyncio
import edge_tts
import pygame

# Premium British male voice fitting the Jarvis persona
VOICE_PERSONA = "en-GB-RyanNeural"

async def _synthesize_voice(text: str, filepath: str):
    """Asynchronously generates MP3 from text using edge-tts."""
    communicate = edge_tts.Communicate(text, VOICE_PERSONA)
    await communicate.save(filepath)

def stop():
    """Instantly stops any ongoing audio playback."""
    try:
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
    except Exception:
        pass

def speak(text: str):
    """Synthesizes and speaks text using high-quality Edge-TTS, ensuring a consistent premium voice."""
    print(f"[Speaker] Speaking: {text}")
    temp_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "temp_speech.mp3")
    
    # Pre-clean if any old temp file exists
    if os.path.exists(temp_path):
        try:
            os.remove(temp_path)
        except Exception:
            pass

    try:
        # Run async generation in a synchronous block
        asyncio.run(_synthesize_voice(text, temp_path))
        
        # Play the generated audio file
        pygame.mixer.init()
        pygame.mixer.music.load(temp_path)
        pygame.mixer.music.play()
        
        # Wait until voice finishes playing or is interrupted
        while pygame.mixer.music.get_busy():
            time.sleep(0.05)
            
        # Clean up pygame mixer references
        pygame.mixer.music.unload()
        pygame.mixer.quit()
        
        # Attempt to delete temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
            
    except Exception as e:
        print(f"[Speaker Error] Edge-TTS failed to generate audio. Please check your internet connection: {e}")

# to test
if __name__ == "__main__":
    print("Testing audio output with premium voice...")
    speak("Hello Sir. My vocal systems are now fully upgraded, online, and operational.")