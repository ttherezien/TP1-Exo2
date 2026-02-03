# TP1-EXO2

Un projet Python pour la Data Mining.

## Prérequis

- Python >= 3.10

## Installation

### Option 1 : Avec `uv` (recommandé)

[uv](https://docs.astral.sh/uv/) est un gestionnaire de paquets Python ultra-rapide écrit en Rust.

#### Installation de uv

Si vous n'avez pas encore installé `uv` :

```bash
# Sur macOS ou Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Sur Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### Installation des dépendances avec uv

```bash
# Créer un environnement virtuel et installer les dépendances
uv sync

# Ou si vous préférez utiliser requirements.txt
uv pip install -r requirements.txt
```

#### Activation de l'environnement (optionnel)

```bash
# uv détecte automatiquement l'environnement virtuel
# Mais vous pouvez l'activer explicitement avec :
source .venv/bin/activate  # Sur macOS/Linux
.venv\Scripts\activate     # Sur Windows
```

#### Exécution

```bash
# Avec uv, vous pouvez exécuter directement sans activer l'environnement
uv run python src/main.py

# Ou après activation de l'environnement
python src/main.py
```

---

### Option 2 : Avec `venv` et `pip` (standard)

#### Création de l'environnement virtuel

```bash
# Créer l'environnement virtuel
python -m venv .venv
```

#### Activation de l'environnement

```bash
# Sur macOS/Linux
source .venv/bin/activate

# Sur Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Sur Windows (cmd)
.venv\Scripts\activate.bat
```

#### Installation des dépendances

```bash
# Une fois l'environnement activé
pip install -r requirements.txt

# Ou installer depuis pyproject.toml
pip install -e .
```

#### Exécution

```bash
# Exécuter votre script (l'environnement doit être activé)
python src/main.py
```

#### Désactivation de l'environnement

```bash
deactivate
```

---

## Comparaison des deux approches

| Aspect | uv | venv + pip |
|--------|-----|-----------|
| **Vitesse** | Très rapide | Standard |
| **Installation** | Une commande | Plusieurs étapes |
| **Compatibilité** | Excellente | Universelle |
| **Courbe d'apprentissage** | Minime | Minime |

---

## Structure du projet

```
.
├── src/                    # Code source
├── .venv/                  # Environnement virtuel
├── pyproject.toml         # Configuration du projet
├── requirements.txt       # Dépendances Python
└── README.md             # Ce fichier
```

## Dépendances principales

- **beautifulsoup4**: Parsing HTML/XML
- **chromadb**: Base de données vectorielle
- **langchain**: Framework pour applications LLM
- **sentence-transformers**: Modèles d'embeddings
- **streamlit**: Framework pour applications web interactives
- **dotenv**: Gestion des variables d'environnement

## Variables d'environnement

Créez un fichier `.env` à la racine du projet si nécessaire :

```bash
# Exemple
OPENAI_API_KEY=votre_clé_ici
```

## Mise à jour des dépendances

### Avec uv

```bash
uv lock --upgrade
uv sync
```

### Avec pip

```bash
pip install --upgrade -r requirements.txt
```

---

## Support

Pour toute question, consultez la documentation officielle :
- [uv Documentation](https://docs.astral.sh/uv/)
- [Python venv Documentation](https://docs.python.org/3/library/venv.html)
