```markdown
# Google ADK Experiments

This repository contains experiments and examples using the [Google Agent Development Kit (ADK)](https://github.com/google/agent-development-kit). It demonstrates two distinct approaches to building and interacting with LLM agents:

1. **API Server Mode**: Running agents via the built-in ADK FastAPI server.
2. **Programmatic Mode**: Running agents directly via Python scripts and async runners.

---

## ⚙️ Prerequisites & Setup

Before running any of the examples, you need to set up your environment, install the dependencies, and authenticate with the Gemini API.

1. **Set up your Python environment and install dependencies:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

```

2. **Add your Gemini API Key:**
Create a `.env` file in the root directory and add your key:
```text
GEMINI_API_KEY="your_actual_api_key_here"

```


*(Note: The `.env` file is intentionally ignored by git for security).*

---

## Approach 1: Running the ADK API Server

The ADK includes a built-in server that automatically wraps your agent in a stateful API. In this repo, it runs the `my_first_agent` application.

### 1. Start the server

Run the following command in your terminal from the root directory:

```bash
adk api_server

```

*The server will start on `http://localhost:8000`.*

### 2. Initialize a Conversation Session

The ADK requires you to explicitly create a session before sending messages. In a new terminal tab, run:

```bash
curl -X POST http://localhost:8000/apps/my_first_agent/users/user_123/sessions/session_1 \
  -H "Content-Type: application/json" \
  -d '{}'

```

### 3. Send a Message

Once the session is created, use the `/run` endpoint to chat with the agent. You must pass the exact same `app_name`, `user_id`, and `sessionId`.

```bash
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "my_first_agent",
    "user_id": "user_123",
    "sessionId": "session_1",
    "message": "What is 2x + 5 = 13?"
  }'

```

*For follow-up questions, just repeat this step! The agent will remember the context of `session_1`.*

---

## Approach 2: Programmatic Execution

If you want to integrate an agent directly into an existing Python application without using the built-in REST API, you can use the ADK's `Runner` class.

This approach is demonstrated in `programatic_agent.py`. It initializes a `math_tutor` agent, creates an in-memory session service, and streams the asynchronous response directly to the console.

### 1. Run the script

With your `.env` file configured and virtual environment active, simply run:

```bash
python programatic_agent.py

```

*The script will automatically authenticate, ask the agent a math question, and print the step-by-step resolution to your terminal.*

```
