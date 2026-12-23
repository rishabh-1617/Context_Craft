import os                       # reads environment variables
from dotenv import load_dotenv  # loads values from the .env file
from openai import OpenAI       # client library for the API

# Step 1: Load the key, URL and model name from .env
load_dotenv()

# Step 2: Create the client (our connection to the LLM provider)
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),    # secret key, never hardcode it
    base_url=os.getenv("LLM_BASE_URL"),  # which provider to call
)

# Step 3: Send a request to the model
response = client.chat.completions.create(
    model=os.getenv("LLM_MODEL"),
    messages=[
        # "system" sets how the bot should behave
        {"role": "system", "content": "You are a helpful tutor."},
        # "user" is the question we are asking
        {"role": "user", "content": "What is an LLM? Answer in two lines."},
    ],
)

# Step 4: Print only the reply text from the response
print(response.choices[0].message.content)