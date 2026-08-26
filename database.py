# database.py
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jarvis_memory.db")

def init_db():
    """Initializes the database and creates the conversations table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            role TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_chat_message(role: str, content: str):
    """Saves a single chat message to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO conversations (role, content) VALUES (?, ?)",
        (role, content)
    )
    conn.commit()
    conn.close()

def get_recent_chat_history(limit: int = 10):
    """Retrieves the last N chat messages from database (ordered chronologically)."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Fetch in reverse chronological order to get latest, then reverse it so it's chronological
    cursor.execute(
        "SELECT role, content FROM conversations ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    
    # Return as list of dicts (chronological order)
    chat_history = [{"role": row[0], "content": row[1]} for row in reversed(rows)]
    return chat_history

def search_past_conversations(query: str, limit: int = 5):
    """Searches past user messages containing specific keywords to recall memory context."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Search user messages containing the query
    search_pattern = f"%{query}%"
    cursor.execute(
        "SELECT timestamp, role, content FROM conversations WHERE content LIKE ? ORDER BY id DESC LIMIT ?",
        (search_pattern, limit)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

# Standalone test
if __name__ == "__main__":
    print("Initializing Database...")
    init_db()
    print("Database Initialized.")
    save_chat_message("user", "Hello Jarvis, test message.")
    save_chat_message("assistant", "Hello Sir, system testing is operational.")
    history = get_recent_chat_history(5)
    print("Recent History:")
    for h in history:
        print(f"[{h['role']}]: {h['content']}")
        
    print("Search Result:")
    results = search_past_conversations("testing")
    for r in results:
        print(f"At {r[0]} | {r[1]}: {r[2]}")
