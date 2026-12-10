from movie_rec.loader import load_movies
from movie_rec.engine import ContentRecommender

df = load_movies()
reco = ContentRecommender().fit(df)
resultats = reco.recommend("The Dark Knight Rises", top_n=5)

print("Recommandations pour The Dark Knight Rises :", resultats)