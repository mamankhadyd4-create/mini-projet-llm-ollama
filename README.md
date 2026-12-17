# Mini-projet LLM et Ollama — Assistant conversationnel intelligent

Application Python permettant de dialoguer avec un modèle de langage (LLM) exécuté
localement grâce à [Ollama](https://ollama.com), avec une interface graphique développée
en [Streamlit](https://streamlit.io).

## 1. Présentation du projet

Ce projet répond au mini-projet "Développement d'un assistant conversationnel
intelligent" : il permet d'envoyer des questions à un modèle de langage local (sans API
payante), de conserver l'historique de la conversation, de changer de modèle, de définir
un prompt système, et d'interagir via une interface web conviviale.

### Fonctionnalités

- Envoi de questions à un LLM local via l'API HTTP d'Ollama.
- Affichage des réponses générées, sous forme de conversation (type chat).
- Historique complet des échanges, conservé pendant la session.
- Réinitialisation de la conversation en un clic.
- Sélection du modèle LLM utilisé parmi ceux installés.
- Prompt système personnalisable (comportement de l'assistant).
- Réglage de la température (créativité des réponses).
- Gestion des erreurs de communication avec Ollama (serveur non démarré, modèle
  manquant, timeout, etc.).

## 2. Présentation du modèle LLM utilisé

Le projet est compatible avec tout modèle disponible sur Ollama. Par défaut, il
propose :

- **llama3.2** (Meta) — modèle généraliste léger, bon compromis rapidité/qualité pour
  un usage local.
- **mistral** (Mistral AI) — modèle performant en français, open-weight.
- **gemma2** (Google) — modèle léger, adapté aux machines avec peu de ressources.

Vous pouvez choisir le modèle que vous souhaitez tester depuis la barre latérale de
l'application, à condition qu'il ait été téléchargé au préalable (voir ci-dessous).

## 3. Installation

### Prérequis

- Python 3.10 ou supérieur.
- [Ollama](https://ollama.com/download) installé sur la machine.

### Étapes

1. Cloner le dépôt :

   ```bash
   git clone https://github.com/<votre-utilisateur>/mini-projet-llm-ollama.git
   cd mini-projet-llm-ollama
   ```

2. Créer un environnement virtuel et installer les dépendances :

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows : .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Démarrer le serveur Ollama et télécharger un modèle :

   ```bash
   ollama serve
   ollama pull llama3.2
   ```

4. Tester le modèle en ligne de commande (facultatif, pour vérification) :

   ```bash
   ollama run llama3.2 "Bonjour, qui es-tu ?"
   ```

## 4. Exécution de l'application

```bash
streamlit run app.py
```

L'application s'ouvre automatiquement dans le navigateur à l'adresse
`http://localhost:8501`.

## 5. Structure du projet

```
mini-projet-llm-ollama/
|
|-- app.py              # Interface utilisateur Streamlit
|-- llm.py               # Communication avec Ollama (API HTTP)
|-- config.py            # Paramètres centraux (modèles, prompt système, etc.)
|-- requirements.txt      # Dépendances Python
|-- README.md
|-- .gitignore
|
|-- utils/
|   |-- __init__.py
|   |-- history.py       # Gestion de l'historique des conversations
|
|-- screenshots/
    |-- interface.png     # Capture d'écran de l'application
```

## 6. Captures d'écran

Voir le dossier [`screenshots/`](screenshots/).

## 7. Remarque sur la vitesse de réponse

Sur une machine sans GPU, un modèle de raisonnement ("thinking", comme `qwen3.5`)
peut mettre plusieurs minutes à répondre car il génère un raisonnement interne avant
sa réponse finale. Pour des réponses plus rapides lors de vos démonstrations,
privilégiez un petit modèle "classique" (sans raisonnement), par exemple :

```bash
ollama pull llama3.2
```

Le paramètre `REQUEST_TIMEOUT` dans `config.py` peut être augmenté si besoin pour les
modèles les plus lents.

## 8. Pistes d'amélioration (bonus)

- Affichage progressif des réponses (streaming) — une fonction `ask_ollama_stream`
  est déjà disponible dans `llm.py`.
- Sauvegarde des conversations dans une base SQLite.
- Export des conversations en PDF ou TXT.
- Système RAG pour interroger des documents PDF.

## Auteur

Projet réalisé dans le cadre du mini-projet "LLM et Ollama".
