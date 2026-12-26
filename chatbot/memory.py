import sqlite3
import uuid
from pathlib import Path


# Find the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Store the database in the main project directory
DB_NAME = BASE_DIR / "contextcraft.db"


# Connect Python to SQLite
def get_connection():

    connection = sqlite3.connect(DB_NAME)

    # Enable foreign key relationships
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# Create database tables
def initialize_database():

    with get_connection() as connection:

        cursor = connection.cursor()

        # Store conversation information
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                session_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Store individual messages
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


# Generate a new conversation ID
def generate_session_id():

    return str(uuid.uuid4())


# Create a conversation
def create_conversation(session_id):

    with get_connection() as connection:

        connection.execute(
            "INSERT INTO conversations (session_id) VALUES (?)",
            (session_id,)
        )


# Check whether a conversation exists
def conversation_exists(session_id):

    with get_connection() as connection:

        cursor = connection.execute(
            "SELECT 1 FROM conversations WHERE session_id = ?",
            (session_id,)
        )

        return cursor.fetchone() is not None


# Save a message
def save_message(session_id, role, content):

    with get_connection() as connection:

        connection.execute(
            """
            INSERT INTO messages (session_id, role, content)
            VALUES (?, ?, ?)
            """,
            (session_id, role, content)
        )


# Retrieve conversation history
def get_conversation_history(session_id):

    with get_connection() as connection:

        cursor = connection.execute(
            """
            SELECT role, content
            FROM messages
            WHERE session_id = ?
            ORDER BY id ASC
            """,
            (session_id,)
        )

        rows = cursor.fetchall()

    # Convert database rows into message dictionaries
    history = []

    for role, content in rows:

        history.append({
            "role": role,
            "content": content
        })

    return history


# Retrieve all conversations
def get_all_conversations():

    with get_connection() as connection:

        cursor = connection.execute(
            """
            SELECT session_id, created_at
            FROM conversations
            ORDER BY created_at DESC
            """
        )

        return cursor.fetchall()

# Retrieve information about one conversation
def get_conversation_details(session_id):

    with get_connection() as connection:

        cursor = connection.execute(
            """
            SELECT session_id, created_at
            FROM conversations
            WHERE session_id = ?
            """,
            (session_id,)
        )

        return cursor.fetchone()


# Run database tests when executing this file directly
if __name__ == "__main__":

    initialize_database()

    session_id = generate_session_id()

    create_conversation(session_id)

    save_message(session_id, "user", "Hello ContextCraft!")

    save_message(
        session_id,
        "assistant",
        "Hello! How can I help you?"
    )

    print("\nConversation History:")

    for message in get_conversation_history(session_id):
        print(message)

    print("\nAll Conversations:")

    print(get_all_conversations())