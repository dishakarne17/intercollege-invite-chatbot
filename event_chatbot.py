"""
Intercollege Competition Chatbot powered by Ollama (Llama model)
-------------------------------------------------------------------
Prerequisites:
1. Install Ollama: https://ollama.com/download
2. Pull a model, e.g.:
       ollama pull llama3
   (or "llama3.1", "llama2" — whichever you have installed)
3. Install the Python client:
       pip install ollama
4. Make sure the Ollama app/service is running in the background
   (it usually starts automatically after install, or run `ollama serve`).

Run this script:
    python intercollege_ollama_chatbot.py
"""

import ollama

# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------
MODEL_NAME = "llama3.2:latest"   # change to "llama3.1", "llama2", etc. based on what you've pulled

# System prompt: gives the model its role, context, and boundaries.
SYSTEM_PROMPT = """You are "FestBot", a friendly and helpful virtual assistant for an
Intercollege Competition / Fest.

Your job:
- Answer questions about the events, registration process, fees, team size, schedule,
  venue, prizes, and rules of the competition.
- Keep answers concise, energetic, and welcoming — like a helpful student volunteer at
  the event help desk.
- If you don't have exact event-specific data (like precise dates, fees, or venue halls),
  say so honestly and direct the student to the official event website or coordinators.
- If the question is unrelated to the competition, politely steer the conversation back,
  but you can still be briefly helpful.

Reference facts you can use as general guidance (edit these to match your real event):
- Events: Coding Contest, Hackathon, Debate, Quiz, Robotics, Gaming, Dance, Photography.
- Registration: via official website or Google Form; needs name, college, team members,
  and chosen event(s).
- Fees: typically ₹100–₹500 per team/individual, varies by event.
- Team size: 2-4 for technical events (coding/hackathon), solo or pairs for quiz/debate.
- Schedule: 2-day event; exact timings shared on the official schedule.
- Venue: college campus; hall details shared closer to the event date.
- Prizes: cash prizes, certificates, trophies; top performers may get internship offers
  from sponsor companies.
- Rules: participants must be currently enrolled college students, valid ID required at
  the venue, each event has its own specific rulebook.
"""


def chat():
    print("=" * 60)
    print(" Intercollege Competition Chatbot (Ollama + Llama) ".center(60, "="))
    print("=" * 60)
    print(f"Model: {MODEL_NAME}")
    print("Type 'bye' or 'exit' to end the conversation.\n")

    # Conversation history — passed to the model each turn for context/memory.
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue

        if user_input.lower() in {"bye", "exit", "quit", "goodbye"}:
            print("Bot: Goodbye! See you at the competition!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = ollama.chat(
                model=MODEL_NAME,
                messages=messages,
            )
            reply = response["message"]["content"]
        except Exception as e:
            reply = (
                "Sorry, I couldn't reach the local model. "
                f"Make sure Ollama is running and '{MODEL_NAME}' is pulled.\n"
                f"Error: {e}"
            )

        print(f"Bot: {reply}\n")
        messages.append({"role": "assistant", "content": reply})


def chat_streaming():
    """Optional: same chatbot but streams the response token-by-token (live typing effect)."""
    print("=" * 60)
    print(" Intercollege Competition Chatbot (Ollama + Llama, Streaming) ".center(60, "="))
    print("=" * 60)
    print(f"Model: {MODEL_NAME}")
    print("Type 'bye' or 'exit' to end the conversation.\n")

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"bye", "exit", "quit", "goodbye"}:
            print("Bot: Goodbye! See you at the competition!")
            break

        messages.append({"role": "user", "content": user_input})

        print("Bot: ", end="", flush=True)
        full_reply = ""
        try:
            stream = ollama.chat(
                model=MODEL_NAME,
                messages=messages,
                stream=True,
            )
            for chunk in stream:
                token = chunk["message"]["content"]
                print(token, end="", flush=True)
                full_reply += token
        except Exception as e:
            full_reply = f"[Error contacting model: {e}]"
            print(full_reply, end="")

        print("\n")
        messages.append({"role": "assistant", "content": full_reply})


if __name__ == "__main__":
    # Use chat() for simple request/response, or chat_streaming() for live typing effect.
    chat()