"""Configuration centrale de l'application."""

# Adresse du serveur Ollama (API HTTP locale)
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_CHAT_ENDPOINT = f"{OLLAMA_BASE_URL}/api/chat"
OLLAMA_TAGS_ENDPOINT = f"{OLLAMA_BASE_URL}/api/tags"

# Modèles proposés par défaut dans l'interface (doivent être téléchargés
# au préalable avec `ollama pull <nom_du_modele>`)
AVAILABLE_MODELS = [
    "qwen3.5:2b",
    "llama3.2",
    "mistral",
    "gemma2",
]

DEFAULT_MODEL = AVAILABLE_MODELS[0]

# Prompt système par défaut : définit le comportement de l'assistant
DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant conversationnel intelligent, clair et concis. "
    "Tu réponds en français sauf si l'utilisateur écrit dans une autre langue."
)

# Paramètres de génération
DEFAULT_TEMPERATURE = 0.7
REQUEST_TIMEOUT = 300  # secondes (certains modèles, notamment les modèles de
# raisonnement type "thinking", peuvent être lents sur une machine sans GPU)
