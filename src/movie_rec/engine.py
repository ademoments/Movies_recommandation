"""Moteur de recommandation de films basé sur TF-IDF et la similarité cosinus."""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

from movie_rec.loader import load_movies


class ContentRecommender:
    """Système de recommandation basé sur le contenu textuel des films.

    Attributes:
        vectorizer: Vectoriseur TF-IDF de scikit-learn.
        df: DataFrame des films indexés.
        tfidf_matrix: Matrice creuse des représentations TF-IDF.
    """

    def __init__(self, stop_words: str = "english") -> None:
        """Initialise le moteur de recommandation.

        Args:
            stop_words: Langue des mots vides à filtrer lors de la vectorisation.
        """
        self.vectorizer = TfidfVectorizer(stop_words=stop_words)
        self.df: pd.DataFrame | None = None
        self.tfidf_matrix = None

    def fit(self, df: pd.DataFrame) -> "ContentRecommender":
        """Ajuste le vectoriseur TF-IDF sur le catalogue fourni.

        Args:
            df: DataFrame préparé contenant les colonnes ``title`` et ``soup``.

        Returns:
            L'instance courante de ``ContentRecommender``.
        """
        self.df = df.reset_index(drop=True)
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df["soup"])
        return self

    def recommend(self, title: str, top_n: int = 3) -> list[tuple[str, float]]:
        """Recommande les films les plus proches d'un titre de référence.

        Args:
            title: Titre du film recherché (insensible à la casse).
            top_n: Nombre de recommandations à renvoyer.

        Returns:
            Liste de tuples ``(titre, score)`` triée par similarité décroissante.

        Raises:
            RuntimeError: Si ``fit`` n'a pas été appelé au préalable.
            ValueError: Si le titre demandé est absent du catalogue.

        Examples:
            >>> df = load_movies()
            >>> rec = ContentRecommender().fit(df)
            >>> results = rec.recommend("Inception", top_n=2)
            >>> len(results)
            2
        """
        if self.df is None or self.tfidf_matrix is None:
            raise RuntimeError("Le modèle doit être entraîné avec .fit() avant prédiction.")

        matches = self.df.index[self.df["title"].str.lower() == title.lower()].tolist()
        if not matches:
            raise ValueError(f"Film introuvable dans le catalogue : '{title}'")

        idx = matches[0]
        cosine_scores = linear_kernel(self.tfidf_matrix[idx], self.tfidf_matrix).flatten()

        similar_indices = cosine_scores.argsort()[::-1]
        similar_indices = [i for i in similar_indices if i != idx][:top_n]

        return [
            (str(self.df.loc[i, "title"]), round(float(cosine_scores[i]), 3))
            for i in similar_indices
        ]