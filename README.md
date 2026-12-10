# movie-rec

Trouver un bon film à regarder quand on a déjà écumé ses classiques, c'est souvent plus long que le film lui-même. **movie-rec** résout le problème simplement : à partir d'un titre que tu as aimé, le package analyse les genres et les synopsis via **TF-IDF** et la **similarité cosinus** pour te sortir les films les plus proches du catalogue.

## Installation

Place-toi à la racine du projet, crée l'environnement virtuel isolé et installe le package en mode éditable avec les outils de développement :

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"