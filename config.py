# config.py

# URL for the local Ollama HTTP API
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Only list models that actually appear in `ollama list`
AVAILABLE_MODELS = [
    "phi3:mini",
    "llama3.2:3b",
]

BASE_PROMPT = (
    "You are a helpful local AI assistant running on the user's PC, "
    "focused on technically correct, practical answers."
)

CONCISE_SUFFIX = " Answer very concisely, using only the key points."
DETAILED_SUFFIX = " Provide detailed, step-by-step reasoning and explanations."
