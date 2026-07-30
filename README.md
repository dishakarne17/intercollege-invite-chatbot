# Intercollege Competition Invitation Assistant

A conversational assistant for the BCA department that helps draft formal invitation letters to invite other colleges' BCA / computer science students to an intercollege competition (coding contest, quiz, hackathon, etc.). Built with **Flask**, **Bootstrap 5**, and **Ollama (Llama 3.2)** running locally.

---

## Features

- Chat interface built with Flask + Bootstrap 5 (no extra CSS/JS files — everything is in `index.html`)
- Collects event details conversationally: event name, type, date, venue, eligibility, registration process, prizes, and contact info
- Asks only for missing details, a few at a time, instead of a long checklist
- Generates a complete, polished, ready-to-send formal invitation letter once enough details are gathered
- Supports revisions — ask it to make the letter shorter, more formal, or add details, and it regenerates accordingly
- Never invents facts (dates, venue, prizes) — asks the user instead of guessing
- Per-session chat history (resets when the server restarts)
- "Reset chat" button to start a fresh conversation
- Typing indicator while waiting for a response

---

## Project Structure

```
intercollege_invite_app/
├── app.py
└── templates/
    └── index.html
```

---

## Prerequisites

1. **Python 3.8+**
2. **Ollama** installed — [https://ollama.com/download](https://ollama.com/download)
3. The **llama3.2:latest** model pulled locally:
   ```bash
   ollama pull llama3.2:latest
   ```
4. Python packages:
   ```bash
   pip install flask ollama
   ```

---

## Running the App

1. Make sure Ollama is running (it usually starts automatically after install; otherwise run `ollama serve`).
2. From the project folder, start the Flask server:
   ```bash
   python app.py
   ```
3. Open your browser at:
   ```
   http://127.0.0.1:5000
   ```
4. Start chatting — tell it about your event, answer its follow-up questions, then ask it to generate the invitation letter.

---

## Example Flow

1. **You:** "We're organizing a coding contest called Code Sprint 2026."
2. **Bot:** Asks for date, venue, eligibility, etc. (a few at a time).
3. **You:** Provide the remaining details.
4. **You:** "Generate the invitation letter."
5. **Bot:** Produces a formal letter addressed to "The Principal / HOD-BCA," ready to send.
6. **You:** "Make it shorter" / "Add the prize details" — bot regenerates as requested.

---

## How It Works

- `app.py` contains a `SYSTEM_PROMPT` that instructs the Llama 3.2 model to act as an invitation-drafting assistant: gather event details conversationally, then produce a formal letter following a set structure (letterhead, subject line, salutation, body paragraphs, closing).
- Each message from the browser is sent to `/chat`, which forwards the full conversation (with the system prompt) to Ollama and returns the model's reply as JSON.
- `templates/index.html` renders the chat UI and handles sending/receiving messages via `fetch()`.

---

## Customizing

Update these values at the top of `app.py` with your actual details before using it:
```python
COLLEGE_NAME = "ABC Institute of Technology"
DEPARTMENT = "BCA (Bachelor of Computer Applications)"
```

You can also edit the letter structure hint inside `SYSTEM_PROMPT` if your college has a specific letter format to follow.

---

## Notes & Limitations

- Chat history is stored in memory (a Python dictionary) and will be lost when the server restarts. For persistent history, connect a database (e.g. SQLite, PostgreSQL).
- This is a local/demo setup (`debug=True`) — not configured for production deployment. Before deploying, disable debug mode, set a proper `secret_key`, and consider using a production WSGI server (e.g. Gunicorn).
- The assistant will not fabricate event details — if you want a complete letter quickly, have your event info (date, venue, contact) ready before chatting.
- Response quality and speed depend on the Llama 3.2 model and your local hardware.

---

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** Bootstrap 5, vanilla JavaScript
- **LLM:** Llama 3.2 via [Ollama](https://ollama.com)
