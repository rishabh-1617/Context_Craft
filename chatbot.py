import os
from dotenv import load_dotenv
from openai import OpenAI


# STEP 1: Load environment variables
load_dotenv()


# STEP 2: Create the Grok API client
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)


# STEP 3: Initialize conversation
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Answer clearly and accurately."
    }
]


# STEP 4: Create the conversational loop
print("\nWelcome to ContextCraft!")
print("Type 'exit' to end the conversation.\n")

while True:

    # Get input from user
    user_input = input("You: ").strip()

    # Check whether user wants to exit
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("\nContextCraft: Goodbye! Have a great day.")
        break

    # Display conversation history
    if user_input.lower() == "/history":
        print("\n--- Conversation History ---\n")

        for message in messages:
            if message["role"] == "system":
                continue

            print(f'{message["role"].upper()}: {message["content"]}')

        print()

        continue

    # Ignore empty messages
    if not user_input:
        continue

    # Add user message to conversation
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send conversation history to Grok
    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages
    )

    # Extract the assistant response
    assistant_reply = response.choices[0].message.content

    # Display the response
    print(f"\nContextCraft: {assistant_reply}\n")

    # Save assistant response in conversation history
    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })