"""Assistant conversationnel intelligent basé sur Ollama (interface Streamlit)."""

import streamlit as st

from config import AVAILABLE_MODELS, DEFAULT_MODEL, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE
from llm import OllamaError, ask_ollama, list_local_models
from utils.history import ConversationHistory

st.set_page_config(page_title="Assistant LLM local (Ollama)", page_icon="🤖", layout="centered")


def init_session_state() -> None:
    """Initialise les variables persistantes de la session Streamlit."""
    if "history" not in st.session_state:
        st.session_state.history = ConversationHistory(DEFAULT_SYSTEM_PROMPT)
    if "model" not in st.session_state:
        st.session_state.model = DEFAULT_MODEL
    if "system_prompt" not in st.session_state:
        st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT
    if "temperature" not in st.session_state:
        st.session_state.temperature = DEFAULT_TEMPERATURE


def sidebar() -> None:
    """Barre latérale : choix du modèle, prompt système, réinitialisation."""
    with st.sidebar:
        st.header("⚙️ Paramètres")

        try:
            local_models = list_local_models()
        except OllamaError:
            local_models = []

        model_options = local_models if local_models else AVAILABLE_MODELS
        if st.session_state.model not in model_options:
            model_options = [st.session_state.model] + model_options

        selected_model = st.selectbox(
            "Modèle LLM utilisé",
            options=model_options,
            index=model_options.index(st.session_state.model),
            help="Le modèle doit avoir été téléchargé au préalable via `ollama pull`.",
        )
        if selected_model != st.session_state.model:
            st.session_state.model = selected_model

        st.session_state.temperature = st.slider(
            "Température (créativité)", 0.0, 1.5, st.session_state.temperature, 0.1
        )

        new_system_prompt = st.text_area(
            "Prompt système (comportement de l'assistant)",
            value=st.session_state.system_prompt,
            height=120,
        )
        if new_system_prompt != st.session_state.system_prompt:
            st.session_state.system_prompt = new_system_prompt
            st.session_state.history.set_system_prompt(new_system_prompt)

        st.divider()

        if st.button("🔄 Nouvelle conversation", use_container_width=True):
            st.session_state.history.reset(st.session_state.system_prompt)
            st.rerun()

        if not local_models:
            st.warning(
                "⚠️ Impossible de récupérer la liste des modèles installés. "
                "Vérifiez qu'Ollama est lancé (`ollama serve`)."
            )


def chat_area() -> None:
    """Zone principale : affichage de la conversation et saisie des questions."""
    st.title("🤖 Assistant conversationnel local")
    st.caption(f"Modèle actif : **{st.session_state.model}**")

    for msg in st.session_state.history.messages:
        if msg["role"] == "system":
            continue
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Posez votre question...")
    if question:
        st.session_state.history.add_message("user", question)
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Réflexion en cours..."):
                try:
                    reponse = ask_ollama(
                        model=st.session_state.model,
                        messages=st.session_state.history.as_ollama_messages(),
                        temperature=st.session_state.temperature,
                    )
                except OllamaError as exc:
                    reponse = f"❌ Erreur : {exc}"
                st.markdown(reponse)

        st.session_state.history.add_message("assistant", reponse)


def main() -> None:
    init_session_state()
    sidebar()
    chat_area()


if __name__ == "__main__":
    main()
