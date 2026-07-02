import streamlit as st
import pickle
import pandas as pd
import requests

TMDB_API_KEY = st.secrets.get("TMDB_API_KEY", "")


@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    """Fetch a movie poster URL from TMDB. Returns None if unavailable."""
    if not TMDB_API_KEY:
        return None
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
        return None
    except requests.RequestException:
        return None


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))

st.title("CineSuggest")
st.caption("Pick a movie you like, and get 5 similar recommendations.")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies["title"].values,
)

if not TMDB_API_KEY:
    st.info(
        "No TMDB API key found, so posters won't load. "
        "Add TMDB_API_KEY under Settings → Secrets in Streamlit Community Cloud, "
        "or in a local .streamlit/secrets.toml file.",
        icon="ℹ️",
    )

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            if poster:
                st.image(poster)
            else:
                st.warning("Poster not available.")
