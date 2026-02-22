import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "movies.csv")

movies = pd.read_csv(DATA_PATH)

cv = CountVectorizer(stop_words="english")
matrix = cv.fit_transform(movies["overview"])

similarity = cosine_similarity(matrix)

def recommend(title):
    if title not in movies["title"].values:
        return []

    idx = movies[movies["title"] == title].index[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    return movies.iloc[[i[0] for i in scores]].to_dict("records")

def chatbot_reply(msg):
    msg = msg.lower()
    if "recommend" in msg:
        return "Please type a movie name like Inception or Titanic 🎬"
    return "I can recommend movies. Try saying: recommend a movie"
