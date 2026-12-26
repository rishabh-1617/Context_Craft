import os
from dotenv import load_dotenv
from openai import OpenAI

# Import memory functions
from chatbot.memory import (
    initialize_database,
    generate_session_id,
    create_conversation,
    save_message,
    get_conversation_history,
    get_all_conversations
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


# Create a new conversation session
def start_new_conversation():

    session_id = generate_session_id()

    create_conversation(session_id)

    print("\nNew conversation started!")

    print(f"Session ID: {session_id}\n")

    return session_id


# Display available conversations
def display_conversations():

    conversations = get_all_conversations()

    if not conversations:

        print("\nNo previous conversations found.")

        return []

    print("\n--- Previous Conversations ---\n")

    for index, conversation in enumerate(conversations, start=1):

        session_id, created_at = conversation

        print(f"{index}. Session: {session_id}")

        print(f"   Created: {created_at}\n")

    return conversations


# Let the user select a conversation
def select_conversation():

    conversations = display_conversations()

    print("Options:")
    print("[N] Start a new conversation")
    print("[R] Resume a previous conversation")

    choice = input("\nYour choice: ").strip().lower()

    # Start a new conversation
    if choice == "n":

        return start_new_conversation()

    # Resume an existing conversation
    elif choice == "r":

        if not conversations:

            print("\nNo conversations available to resume.")

            return start_new_conversation()

        while True:

            selection = input(
                "\nEnter conversation number: "
            ).strip()

            if selection.isdigit():

                number = int(selection)

                if 1 <= number <= len(conversations):

                    session_id = conversations[number - 1][0]

                    print("\nPrevious conversation resumed!")

                    print(f"Session ID: {session_id}\n")

                    return session_id

            print("Invalid selection. Please try again.")

    else:

        print("\nInvalid choice. Starting a new conversation.")

        return start_new_conversation()


# Initialize database
initialize_database()


# Select or create a conversation
session_id = select_conversation()


# Display welcome message
print("\nContextCraft is ready!")

print("Commands:")
print("/history - View conversation history")
print("/new     - Start a new conversation")
print("exit     - Close ContextCraft\n")


# Main conversational loop
while True:

    user_input = input("You: ").strip()


    # Exit application
    if user_input.lower() in ["exit", "quit", "bye"]:

        print("\nContextCraft: Goodbye! Have a great day.")

        break


    # Ignore empty messages
    if not user_input:
        continue


    # Display conversation history
    if user_input.lower() == "/history":

        history = get_conversation_history(session_id)

        print("\n--- Conversation History ---\n")

        for message in history:

            print(
                f'{message["role"].upper()}: {message["content"]}'
            )

        print()

        continue


    # Start another conversation without closing the application
    if user_input.lower() == "/new":

        session_id = start_new_conversation()

        continue


    # Save the user's message
    save_message(
        session_id,
        "user",
        user_input
    )


    # Retrieve conversation history from SQLite
    conversation_history = get_conversation_history(session_id)


    # Select recent messages for Groq
    recent_messages = manage_memory(conversation_history)


    # Construct messages for the API
    messages = [SYSTEM_MESSAGE] + recent_messages


    try:

        # Send conversation to Groq
        response = client.chat.completions.create(
            model=os.getenv("LLM_MODEL"),
            messages=messages
        )


        # Extract assistant response
        assistant_reply = response.choices[0].message.content


        if assistant_reply is None:

            print("\nContextCraft: Empty response received.\n")

            continue


        # Save assistant response
        save_message(
            session_id,
            "assistant",
            assistant_reply
        )


        # Display assistant response
        print(f"\nContextCraft: {assistant_reply}\n")


    except Exception as error:

        print(f"\nAn error occurred: {error}\n")