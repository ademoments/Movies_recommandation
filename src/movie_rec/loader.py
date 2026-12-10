"""Chargement et préparation du catalogue de films TMDB."""

import json
from io import StringIO
from importlib.resources import files
import pandas as pd


def _parse_names(json_str: str) -> str:
    """Extrait les valeurs du champ 'name' d'une chaîne JSON TMDB."""
    if not isinstance(json_str, str) or not json_str.strip():
        return ""
    try:
        items = json.loads(json_str)
        return " ".join(item["name"] for item in items if "name" in item)
    except json.JSONDecodeError:
        return json_str


def load_movies(csv_path: str | None = None) -> pd.DataFrame:
    """Charge le catalogue de films et prépare la colonne textuelle combinée.

    Si aucun chemin externe n'est fourni, charge le jeu de données embarqué
    dans le package via ``importlib.resources``.

    Args:
        csv_path: Chemin optionnel vers un fichier CSV externe contenant les
            colonnes ``title``, ``genres`` et ``overview``.

    Returns:
        DataFrame nettoyé contenant une colonne ``soup`` regroupant genres,
        mots-clés (si présents) et synopsis.

    Raises:
        ValueError: Si une des colonnes obligatoires est absente du fichier.

    Examples:
        >>> df = load_movies()
        >>> "Avatar" in df["title"].values
        True
    """
    if csv_path is None:
        raw_csv = files("movie_rec").joinpath("movies.csv").read_text(encoding="utf-8")
        df = pd.read_csv(StringIO(raw_csv))
    else:
        df = pd.read_csv(csv_path)

    required_cols = {"title", "genres", "overview"}
    if not required_cols.issubset(df.columns):
        missing = required_cols - set(df.columns)
        raise ValueError(f"Colonnes manquantes dans le dataset : {missing}")

    df = df.dropna(subset=["title"]).copy()
    genres_text = df["genres"].apply(_parse_names)
    keywords_text = (
        df["keywords"].apply(_parse_names) if "keywords" in df.columns else ""
    )
    overview_text = df["overview"].fillna("")

    df["soup"] = genres_text + " " + keywords_text + " " + overview_text

    return df.reset_index(drop=True)