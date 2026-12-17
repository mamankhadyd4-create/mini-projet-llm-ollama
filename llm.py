"""Module de communication avec le serveur Ollama via son API HTTP."""

from typing import Generator

import requests

from config import (
    DEFAULT_TEMPERATURE,
    OLLAMA_CHAT_ENDPOINT,
    OLLAMA_TAGS_ENDPOINT,
    REQUEST_TIMEOUT,
)


class OllamaError(Exception):
    """Erreur levée en cas de problème de communication avec Ollama."""


def list_local_models() -> list[str]:
    """Retourne la liste des modèles actuellement téléchargés dans Ollama."""
    try:
        response = requests.get(OLLAMA_TAGS_ENDPOINT, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        return [model["name"] for model in data.get("models", [])]
    except requests.exceptions.RequestException as exc:
        raise OllamaError(
            "Impossible de contacter Ollama. Vérifiez qu'il est bien lancé "
            "(commande `ollama serve`)."
        ) from exc


def ask_ollama(
    model: str,
    messages: list[dict],
    temperature: float = DEFAULT_TEMPERATURE,
) -> str:
    """Envoie une conversation complète (historique + nouvelle question) à Ollama
    et retourne la réponse générée en une seule fois (pas de streaming).

    `messages` est une liste de dicts au format {"role": ..., "content": ...}
    avec role dans {"system", "user", "assistant"}.
    """
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
    }

    try:
        response = requests.post(
            OLLAMA_CHAT_ENDPOINT, json=payload, timeout=REQUEST_TIMEOUT
        )
        response.raise_for_status()
    except requests.exceptions.ConnectionError as exc:
        raise OllamaError(
            "Connexion à Ollama impossible. Lancez le serveur avec `ollama serve` "
            "et vérifiez que le modèle est bien téléchargé."
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise OllamaError(
            "Le serveur Ollama met trop de temps à répondre (timeout)."
        ) from exc
    except requests.exceptions.HTTPError as exc:
        raise OllamaError(f"Erreur HTTP renvoyée par Ollama : {exc}") from exc

    try:
        data = response.json()
        return data["message"]["content"]
    except (ValueError, KeyError) as exc:
        raise OllamaError("Réponse inattendue reçue depuis Ollama.") from exc


def ask_ollama_stream(
    model: str,
    messages: list[dict],
    temperature: float = DEFAULT_TEMPERATURE,
) -> Generator[str, None, None]:
    """Variante en streaming : génère la réponse morceau par morceau (bonus)."""
    import json

    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }

    try:
        with requests.post(
            OLLAMA_CHAT_ENDPOINT, json=payload, stream=True, timeout=REQUEST_TIMEOUT
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if not line:
                    continue
                chunk = json.loads(line)
                content = chunk.get("message", {}).get("content", "")
                if content:
                    yield content
                if chunk.get("done"):
                    break
    except requests.exceptions.RequestException as exc:
        raise OllamaError(f"Erreur pendant le streaming avec Ollama : {exc}") from exc
