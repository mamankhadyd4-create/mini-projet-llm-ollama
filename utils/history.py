"""Gestion de l'historique des conversations."""

from datetime import datetime


class ConversationHistory:
    """Représente l'historique des échanges d'une conversation.

    Chaque message est un dict : {"role": str, "content": str, "timestamp": str}
    avec role dans {"system", "user", "assistant"}.
    """

    def __init__(self, system_prompt: str | None = None):
        self.messages: list[dict] = []
        if system_prompt:
            self.set_system_prompt(system_prompt)

    def set_system_prompt(self, system_prompt: str) -> None:
        """Définit (ou remplace) le message système en tête de l'historique."""
        self.messages = [
            msg for msg in self.messages if msg["role"] != "system"
        ]
        self.messages.insert(
            0,
            {
                "role": "system",
                "content": system_prompt,
                "timestamp": datetime.now().isoformat(timespec="seconds"),
            },
        )

    def add_message(self, role: str, content: str) -> None:
        """Ajoute un message (utilisateur ou assistant) à l'historique."""
        self.messages.append(
            {
                "role": role,
                "content": content,
                "timestamp": datetime.now().isoformat(timespec="seconds"),
            }
        )

    def as_ollama_messages(self) -> list[dict]:
        """Retourne l'historique au format attendu par l'API Ollama
        (uniquement role + content, sans les métadonnées)."""
        return [
            {"role": msg["role"], "content": msg["content"]} for msg in self.messages
        ]

    def reset(self, system_prompt: str | None = None) -> None:
        """Réinitialise la conversation, en conservant éventuellement un
        nouveau prompt système."""
        self.messages = []
        if system_prompt:
            self.set_system_prompt(system_prompt)

    def is_empty(self) -> bool:
        """Vrai si aucun échange utilisateur/assistant n'a encore eu lieu."""
        return not any(msg["role"] in ("user", "assistant") for msg in self.messages)

    def to_text(self) -> str:
        """Exporte la conversation sous forme de texte lisible (bonus export)."""
        lines = []
        for msg in self.messages:
            if msg["role"] == "system":
                continue
            prefix = "Vous" if msg["role"] == "user" else "Assistant"
            lines.append(f"[{msg['timestamp']}] {prefix} : {msg['content']}")
        return "\n\n".join(lines)
