import streamlit as st
import pickle
import pandas as pd
import requests
from dotenv import load_dotenv
import os

try:
    API_KEY = st.secrets["OMDB_API_KEY"]
except:
    load_dotenv()
    API_KEY = os.getenv("OMDB_API_KEY")

if os.path.exists("posters.csv"):
    posters_df = pd.read_csv("posters.csv")
else:
    posters_df = pd.DataFrame(
        columns=["movie_id", "poster_url"]
    )

poster_dict = dict(
    zip(
        posters_df['movie_id'],
        posters_df['poster_url']
    )
)

def fetch_poster(movie_id, title):
        # Check cache first
        if movie_id in poster_dict:
            return poster_dict[movie_id]

        # Fetch from OMDb
        url = f"https://www.omdbapi.com/?t={title}&apikey={API_KEY}"

        data = requests.get(url).json()

        poster_url = data.get("Poster", "")

        if poster_url == "N/A":
            poster_url = ""

        poster_dict[movie_id] = poster_url

        pd.DataFrame({
            "movie_id": [movie_id],
            "poster_url": [poster_url]
        }).to_csv(
            "posters.csv",
            mode="a",
            header=False,
            index=False
        )

        return poster_url

def recommend(movie):
        movie_index = movies[movies['title'] == movie].index[0]

        distances = similarity[movie_index]

        movies_list = sorted(
            list(enumerate(distances)),
            reverse=True,
            key=lambda x: x[1]
        )[1:6]

        recommended_movies = []
        recommended_posters = []

        for i in movies_list:
            movie_title = movies.iloc[i[0]].title
            movie_id = movies.iloc[i[0]].movie_id

            poster = fetch_poster(movie_id, movie_title)

            recommended_movies.append(movie_title)
            recommended_posters.append(poster)

        return recommended_movies, recommended_posters


movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))
st.title('🎬 Movie Recommender System')

st.markdown(
    "Discover movies similar to your favorites using a content-based recommendation engine."
)

selected_movie_name = st.selectbox(
    'Select movie', movies['title'].values
)

if st.button('Recommend'):

    with st.spinner('Finding recommendations...'):

        recommended_movies, recommended_posters = recommend(
            selected_movie_name
        )

    cols = st.columns(5)

    for i in range(5):

        with cols[i]:

            if recommended_posters[i]:
                st.image(recommended_posters[i])
            else:
                st.write("Poster unavailable")

            st.write(recommended_movies[i])