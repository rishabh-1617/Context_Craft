import os
from dotenv import load_dotenv
from openai import OpenAI

# Import memory functions from our memory module
from chatbot.memory import (
    initialize_database,
    generate_session_id,
    create_conversation,
    save_message,
    get_conversation_history
)


# Load environment variables
load_dotenv()


# Initialize Groq client
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)


# System instructions for the AI
SYSTEM_MESSAGE = {
    "role": "system",
    "content": "You are a helpful AI assistant. Answer clearly and accurately."
}


# Short-term memory configuration
MAX_HISTORY_MESSAGES = 10


# Select recent messages for the model
def manage_memory(messages):

    if len(messages) > MAX_HISTORY_MESSAGES:
        messages = messages[-MAX_HISTORY_MESSAGES:]

    return messages


# Initialize database
initialize_database()


# Create a new conversation session
session_id = generate_session_id()

create_conversation(session_id)


# Welcome message
print("\nWelcome to ContextCraft!")

print("Your new conversation has started.")

print(f"Session ID: {session_id}")

print("Type '/history' to view conversation history.")

print("Type 'exit' to end the conversation.\n")


# Main conversational loop
while True:

    # Get user input
    user_input = input("You: ").strip()


    # Exit application
    if user_input.lower() in ["exit", "quit", "bye"]:

        print("\nContextCraft: Goodbye! Have a great day.")

        break


    # Ignore empty messages
    if not user_input:
        continue


    # Display complete conversation history
    if user_input.lower() == "/history":

        history = get_conversation_history(session_id)

        print("\n--- Conversation History ---\n")

        for message in history:

            print(
                f'{message["role"].upper()}: {message["content"]}'
            )

        print()

        continue


    # Save the user's message in SQLite
    save_message(
        session_id,
        "user",
        user_input
    )


    # Retrieve conversation history from SQLite
    conversation_history = get_conversation_history(session_id)


    # Apply short-term memory management
    recent_messages = manage_memory(conversation_history)


    # Construct messages for Groq
    messages = [SYSTEM_MESSAGE] + recent_messages


    try:

        # Send messages to Groq
        response = client.chat.completions.create(
            model=os.getenv("LLM_MODEL"),
            messages=messages
        )


        # Extract AI response
        assistant_reply = response.choices[0].message.content


        # Handle an empty response
        if assistant_reply is None:

            print("\nContextCraft: The model returned an empty response.\n")

            continue


        # Save assistant response in SQLite
        save_message(
            session_id,
            "assistant",
            assistant_reply
        )


        # Display response
        print(f"\nContextCraft: {assistant_reply}\n")


    except Exception as error:

        print(f"\nAn error occurred: {error}\n")