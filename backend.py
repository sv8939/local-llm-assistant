# backend.py

import requests
from datetime import datetime
from config import (
    OLLAMA_API_URL,
    BASE_PROMPT,
    CONCISE_SUFFIX,
    DETAILED_SUFFIX,
)

# -------- CHAT LOGIC --------

def chat_with_ollama(message, history, model_name, style):
    """
    message: latest user message (string)
    history: list of turns from Gradio ChatInterface
    model_name: selected model from dropdown
    style: 'Concise' or 'Detailed'
    """

    # Normalize history into a list of (user, ai) string pairs
    safe_history = []
    if history:
        for turn in history:
            if isinstance(turn, (list, tuple)) and len(turn) >= 2:
                user_raw, ai_raw = turn[0], turn[1]
                user_msg = str(user_raw) if user_raw is not None else ""
                ai_msg = str(ai_raw) if ai_raw is not None else ""
                safe_history.append((user_msg, ai_msg))

    # Choose system prompt style
    if style == "Concise":
        system_prompt = BASE_PROMPT + CONCISE_SUFFIX
    else:
        system_prompt = BASE_PROMPT + DETAILED_SUFFIX

    # Build conversation text
    lines = [f"System: {system_prompt}"]
    for user_msg, ai_msg in safe_history:
        if user_msg.strip():
            lines.append(f"User: {user_msg}")
        if ai_msg.strip():
            lines.append(f"AI: {ai_msg}")
    lines.append(f"User: {message}")
    lines.append("AI:")

    prompt = "\n".join(lines)

    payload = {
        "model": model_name,
        "prompt": prompt,
        "stream": False,
    }

    # Call Ollama HTTP API
    try:
        res = requests.post(OLLAMA_API_URL, json=payload, timeout=120)
    except Exception as e:
        return f"Error: could not reach the local model server ({e})."

    if res.status_code != 200:
        return f"Error from model server ({res.status_code}): {res.text}"

    try:
        data = res.json()
    except Exception as e:
        return f"Error: invalid JSON from model server ({e})."

    reply = data.get("response")
    if not isinstance(reply, str):
        return "Error: model response did not contain valid text."

    reply = reply.strip()
    if not reply:
        return "The model did not return any text."

    return reply


# -------- EXPORT LOGIC --------

def export_history_to_file(history):
    """
    history: whatever ChatInterface.chatbot holds
    Writes chat to a timestamped .txt file and returns a status message.
    """

    if not history:
        return "No conversation yet to export."

    lines = []

    # History entries can have more structure; convert defensively to strings
    for turn in history:
        if isinstance(turn, (list, tuple)) and len(turn) >= 2:
            user_raw = turn[0]
            ai_raw = turn[1]
            user_msg = str(user_raw) if user_raw is not None else ""
            ai_msg = str(ai_raw) if ai_raw is not None else ""
            if user_msg.strip():
                lines.append(f"User: {user_msg}")
            if ai_msg.strip():
                lines.append(f"AI: {ai_msg}")
        else:
            # Fallback: dump the whole turn as a string
            lines.append(f"Turn: {str(turn)}")

    if not lines:
        return "No valid messages found in history to export."

    text = "\n".join(lines)
    filename = f"chat_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(text)
        return f"Chat exported to {filename} (same folder as app.py)."
    except Exception as e:
        return f"Failed to export chat: {e}"
