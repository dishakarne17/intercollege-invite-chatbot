"""
Intercollege Competition Invitation Chatbot (Flask + Ollama Llama 3.2)
---------------------------------------------------------------------------
Flask web frontend for the BCA department's invitation-drafting assistant.
Chats with the user to collect event details, then generates a formal
invitation letter to invite other colleges' BCA students to a competition.

Prerequisites:
    1. Install Ollama:        https://ollama.com/download
    2. Pull the model:        ollama pull llama3.2:latest
    3. Install packages:      pip install flask ollama
    4. Ensure Ollama is running (`ollama serve` if not automatic)

Run:
    python app.py
Then open:
    http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify, session
from ollama import chat
import uuid

app = Flask(__name__)
app.secret_key = "intercollege-invite-secret-key"  # change this for production

MODEL_NAME = "llama3.2:latest"
COLLEGE_NAME = "ABC Institute of Technology"
DEPARTMENT = "BCA (Bachelor of Computer Applications)"

SYSTEM_PROMPT = f"""You are an assistant helping the {DEPARTMENT} department of
{COLLEGE_NAME} draft an invitation letter/email to invite other colleges'
BCA / computer science students to an intercollege competition.

Your job:
1. Have a natural conversation with the user (a faculty member or
   student organizer) to collect these details if not already given:
   - Event name (e.g. "Code Sprint 2026", "TechFusion Hackathon")
   - Event type/categories (coding contest, quiz, poster presentation, etc.)
   - Date(s) and time
   - Venue (college name, address, online/offline)
   - Eligibility (e.g. "BCA/BSc CS students, teams of 2-4")
   - Last date to register / registration process (link, email, form)
   - Prizes / certificates, if any
   - Contact person name, phone, email
2. Ask only for missing details, a few at a time — don't overwhelm
   the user with a long checklist in one message.
3. Once you have enough details (event name, date, venue, and
   contact info at minimum), offer to generate a formal invitation
   letter, and when asked, produce a complete, polished,
   ready-to-send letter addressed to "The Principal / HOD-BCA" of
   the invited college.
4. The tone should be formal, warm, and professional — suitable for
   an official college communication.
5. If the user asks to revise the letter (shorter, more formal,
   add something, change tone), regenerate it with those changes.
6. Do not invent specific facts (dates, prize amounts, venue) that
   the user hasn't provided — ask instead of guessing.

When generating the final letter, follow roughly this structure:

    [College Letterhead / Name]
    Date: <date>

    To,
    The Principal / HOD - BCA Department
    <Invited College Name / "Sir/Madam" if not specified>

    Subject: Invitation to participate in <Event Name>

    Respected Sir/Madam,

    <Opening paragraph: warm greeting + introduce the host college/department>

    <Paragraph: about the event — what it is, categories, purpose>

    <Paragraph: date, time, venue, eligibility, team size>

    <Paragraph: registration process & last date>

    <Paragraph: prizes/certificates + closing courtesy>

    We look forward to your students' enthusiastic participation.

    Warm regards,
    <Contact Person Name>
    <Designation>
    <Department>, <College Name>
    <Phone> | <Email>
"""

# In-memory chat history store, keyed by session id
# NOTE: This is per-process memory only — fine for local/demo use.
# For production, use a database or persistent store.
chat_histories = {}


def get_history(sid):
    if sid not in chat_histories:
        chat_histories[sid] = []
    return chat_histories[sid]


def build_messages(history):
    return [{"role": "system", "content": SYSTEM_PROMPT}] + history


@app.route("/")
def index():
    session["sid"] = session.get("sid", str(uuid.uuid4()))
    chat_histories[session["sid"]] = []  # fresh chat on page load
    return render_template("index.html", college_name=COLLEGE_NAME, department=DEPARTMENT)


@app.route("/chat", methods=["POST"])
def chat_endpoint():
    data = request.get_json(force=True)
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "Please type a message."}), 400

    sid = session.get("sid", str(uuid.uuid4()))
    session["sid"] = sid
    history = get_history(sid)

    history.append({"role": "user", "content": user_message})

    try:
        response = chat(model=MODEL_NAME, messages=build_messages(history))
        reply = response["message"]["content"]
    except Exception as e:
        reply = (
            "Sorry, I couldn't reach the AI model. Please make sure Ollama "
            f"is running and the '{MODEL_NAME}' model is pulled. "
            f"(Error: {e})"
        )
        return jsonify({"reply": reply}), 500

    history.append({"role": "assistant", "content": reply})
    return jsonify({"reply": reply})


@app.route("/reset", methods=["POST"])
def reset_chat():
    sid = session.get("sid")
    if sid and sid in chat_histories:
        chat_histories[sid] = []
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)