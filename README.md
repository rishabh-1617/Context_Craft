# ContextCraft 🤖

ContextCraft is a simple LLM-powered conversational chatbot built using Python and the Grok API.

The project uses the OpenAI Python SDK to communicate with xAI's OpenAI-compatible API.

It is being developed as a hands-on AI Engineering learning project, focusing on LLM integration, conversational loops, conversation history, and memory management.

## 🚀 Features

- Integration with Grok API.
- OpenAI-compatible Python SDK.
- Interactive conversational loop.
- System prompt configuration.
- Conversation history management.
- Exit commands.
- Groq API integration using the OpenAI-compatible Python SDK.
- SQLite-based persistent conversation storage.
- Unique session IDs for individual conversations.
- Automatic saving of user and assistant messages.
- Conversation history retrieval.
- Short-term conversation context management.
- Session management for multiple conversations.
- Ability to start new conversations.
- Ability to resume previously saved conversations.
- Conversation selection at application startup.
- Separate conversation histories for individual sessions.

## 🛠️ Tech Stack

- Python
- Grok API
- OpenAI Python SDK
- python-dotenv
- Git and GitHub

## 📁 Project Structure

```text
ContextCraft/
│
├── chatbot.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

The project structure will evolve as additional components are implemented.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/rishabh-1617/Context_Craft.git
cd Context_Craft
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
LLM_API_KEY=your_grok_api_key
LLM_BASE_URL=https://api.x.ai/v1
LLM_MODEL=your_supported_grok_model
```

Replace the placeholder values with your actual API credentials and model.

Never upload your `.env` file or expose your API key publicly.

### 6. Run the chatbot

```bash
python chatbot.py
```

## 💬 Available Commands

## Available Commands

| Command | Description |
|---|---|
| /history | Display current conversation history |
| /new | Start a new conversation |
| exit | Exit the application |

## 📚 Learning Objectives

This project explores fundamental AI Engineering concepts:

1. LLM API integration.
2. OpenAI-compatible API architecture.
3. Conversational loops.
4. Message roles and conversation history.
5. Short-term conversational memory.
6. Prompt engineering.
7. Context window management.
8. Error handling and reliability.

## 👨‍💻 Author

Rishabh Prajapati

GitHub: [rishabh-1617](https://github.com/rishabh-1617)

---

*Built as a hands-on journey into AI Engineering.*