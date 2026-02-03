# TP1-EXO2

Une application web interactive pour extraire et discuter du contenu de pages web en utilisant l'IA et la recherche vectorielle (RAG).

![Démo Chat with Website](assets/demo.png)

## Prérequis

- Python >= 3.10
- LM Studio (pour exécuter les modèles localement)

## Installation

### Avec `uv` (recommandé)

```bash
# Installer les dépendances
uv sync

# Ou avec requirements.txt
uv pip install -r requirements.txt
```

### Avec `venv` et `pip`

```bash
# Créer et activer l'environnement
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# ou .venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt
```

## Configuration des modèles LLM

### Option 1 : LM Studio (Local)

1. Téléchargez [LM Studio](https://lmstudio.ai/)
2. Téléchargez le modèle `google/gemma-3-1b` dans l'onglet "Discover"
3. Démarrez le serveur dans l'onglet "Local Server"
4. Modifiez `src/constants.py` :
   ```python
   c_API = "http://127.0.0.1:1234/v1"
   c_MODEL_LLM_NAME = "google/gemma-3-1b"
   ```


## Lancement

```bash
# Avec uv
uv run streamlit run src/app.py

# Avec venv activé
streamlit run src/app.py
```

Accédez à l'application sur `http://localhost:8501`

## Fonctionnalités

- Chargement du contenu d'une page web
- Stockage vectoriel avec ChromaDB
- Recherche par similarité
- Chat basé sur le RAG (Retrieval Augmented Generation)
- Interface Streamlit interactive
