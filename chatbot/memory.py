import sqlite3
import uuid


# Name of our database file
DB_NAME = "contextcraft.db"


# Connect Python to the SQLite database
def get_connection():
    connection = sqlite3.connect(DB_NAME)

    # Enable foreign key relationships
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# Create the required database tables
def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Store information about each conversation
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            session_id TEXT PRIMARY KEY,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Store messages belonging to conversations
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (session_id)
            REFERENCES conversations(session_id)
            ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


# Create a new conversation
def create_conversation(session_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO conversations (session_id) VALUES (?)",
        (session_id,)
    )

    connection.commit()
    connection.close()


# Save a user or assistant message
def save_message(session_id, role, content):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO messages (session_id, role, content)
        VALUES (?, ?, ?)
        """,
        (session_id, role, content)
    )

    connection.commit()
    connection.close()


# Retrieve all messages from a conversation
def get_conversation_history(session_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT role, content
        FROM messages
        WHERE session_id = ?
        ORDER BY id ASC
        """,
        (session_id,)
    )

    rows = cursor.fetchall()
    connection.close()

    # Convert database rows into dictionaries
    history = []

    for role, content in rows:
        history.append({
            "role": role,
            "content": content
        })

    return history


# Retrieve all conversations
def get_all_conversations():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT session_id, created_at FROM conversations ORDER BY created_at DESC"
    )

    conversations = cursor.fetchall()
    connection.close()

    return conversations


# Run this section when testing this file directly
if __name__ == "__main__":

    # Create database tables
    initialize_database()

    # Generate a unique ID for the test conversation
    test_session = str(uuid.uuid4())

    # Create a conversation
    create_conversation(test_session)

    # Save sample messages
    save_message(test_session, "user", "Hello ContextCraft!")

    save_message(
        test_session,
        "assistant",
        "Hello! How can I help you?"
    )

    # Retrieve saved messages
    history = get_conversation_history(test_session)

    print("\nConversation History:")

    for message in history:
        print(message)