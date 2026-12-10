# **_movie-rec_** - Moteur de Recommandation de Films

## **Présentation du projet**

Dans le cadre de notre Master 2 Machine Learning pour la Science des Données (MLSD) à l’Université Paris Cité, nous avons réalisé ce projet dans le cadre du cours de Packaging. L’objectif est de transformer un algorithme de recommandation basé sur le contenu en un véritable package Python installable, reproductible, documenté automatiquement et prêt à être distribué.

Le projet s'appuie sur le jeu de données TMDB 5000 Movies, regroupant les métadonnées de près de 5 000 films (genres, mots-clés, synopsis). À partir d'un titre de référence, le moteur analyse la proximité sémantique entre les œuvres pour recommander les films les plus pertinents.

## **Objectifs**
1. **Structurer** le code selon les standards modernes du packaging Python (`src-layout` et fichier `pyproject.toml` piloté par `hatchling`).
2. **Isoler et gérer** les ressources embarquées (catalogue CSV) proprement via `importlib.resources`, sans dépendre du répertoire d'exécution.
3. **Implémenter** un moteur de recommandation basé sur le contenu (prétraitement JSON, vectorisation TF-IDF et calcul de similarité cosinus).
4. **Documenter et valider** automatiquement le package grâce aux docstrings au format Google, aux doctests (`pytest`) et à la génération d'un site web statique via **Sphinx**.

## **Pipeline du projet**
Le flux de traitement suit une architecture modulaire :
- **Chargement et nettoyage (`loader.py`) :** Extraction des champs JSON (`genres`, `keywords`), fusion avec le synopsis (`overview`) et création d'une signature textuelle unique (`soup`).
- **Vectorisation et recommandation (`engine.py`) :** Transformation des descriptions en matrice TF-IDF (`scikit-learn`) et calcul des scores de similarité cosinus (`linear_kernel`) pour classer les films les plus proches.

## **Structure du projet**

L'architecture du projet suit le modèle `src-layout` afin de séparer strictement le code source installable des scripts d'exécution et de la documentation :

- `pyproject.toml` : configuration du build (`hatchling`), des dépendances (`pandas`, `scikit-learn`) et des extras de développement (`sphinx`, `pytest`).
- `src/movie_rec/` : répertoire principal du package d'import :
  - `__init__.py` : initialise le package Python.
  - `loader.py` : chargement sécurisé du catalogue embarqué via `importlib.resources` et préparation des données.
  - `engine.py` : classe `ContentRecommender` implémentant l'entraînement TF-IDF et la recommandation.
  - `movies.csv` : base de données TMDB 5000 embarquée dans l'archive du package.
- `scripts/test.py` : script de démonstration externe sollicitant le package installé.
- `doc/` : configuration et sources de la documentation Sphinx (`source/conf.py`, `source/index.rst`).
- `README.md` : présentation et guide d'utilisation du projet.

## **Prérequis**

- Python 3.11 ou supérieur.
- Un environnement virtuel isolé (`venv`).

## **Instructions pour reproduire le projet**

### Créer l'environnement virtuel et installer le package
À la racine du projet, créez et activez votre environnement virtuel, puis installez le package en mode éditable (`-e`) avec l'extra `dev` :

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```
*(Sous Windows PowerShell, activez l'environnement avec `.venv\Scripts\activate`.)*

### Exécution
Une fois le package installé dans l'environnement virtuel, vous pouvez lancer le script de démonstration depuis la racine :

```bash
python scripts/test.py
```

Ou importer directement le package depuis n'importe quel répertoire :

```python
from movie_rec.loader import load_movies
from movie_rec.engine import ContentRecommender

df = load_movies()
reco = ContentRecommender().fit(df)
print(reco.recommend("The Dark Knight Rises", top_n=5))
```

### Vérification des doctests et génération de la documentation Sphinx
Pour vérifier que les exemples intégrés dans les docstrings s'exécutent sans erreur :

```bash
pytest --doctest-modules src/movie_rec
```

Pour générer la documentation HTML de l'API à partir des docstrings Google :

```bash
sphinx-apidoc -o doc/source/api src/movie_rec
sphinx-build -b html doc/source doc/_build/html
```
Ouvrez ensuite `doc/_build/html/index.html` dans un navigateur web pour consulter la documentation.

## Résultats clés
- Le package est entièrement autonome et importable depuis n'importe quel répertoire système sans manipulation de `sys.path`.
- Sur une requête telle que *"The Dark Knight Rises"*, le moteur restitue avec cohérence les œuvres de la même saga et du même univers (*The Dark Knight* avec un score de 0.441, *Batman Returns* à 0.404, *Batman* à 0.368, *Batman Forever* à 0.335 et *Batman Begins* à 0.318).
- La documentation technique de l'API est générée et synchronisée automatiquement avec le code source via Sphinx et Napoleon.

## Remerciements
Merci d’avoir pris le temps de lire cette documentation. Ce projet nous a permis de mettre en pratique les bonnes pratiques d'ingénierie logicielle appliquées à la Data Science, du packaging distributif à la documentation automatisée. Bonne exploration du code source !

Djibril DAHOUB
Adem BOUNAIDJA RACHEDI
Neil FERDJOUKH