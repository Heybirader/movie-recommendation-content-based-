import streamlit as st
import requests

from recommender import movies, recommend

# TMDB API
API_TOKEN = st.secrets["TMDB_ACCESS_TOKEN"]

def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {API_TOKEN}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    poster_path = data.get("poster_path")

    if poster_path:
        return f"https://image.tmdb.org/t/p/w500{poster_path}"

    return None


# Streamlit frontend
st.set_page_config(
    page_title="Movies Buddies",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movies Buddies")

st.write("Discover movies similar to your favourites!")

selected_movie = st.selectbox(
    "Choose your favourite movie",
    movies['title'].values
)

if st.button("Recommend Movies"):

    results = recommend(selected_movie)

    st.subheader("Recommended Movies")

    cols = st.columns(5)

    for col, (movie_id, movie_name) in zip(cols, results):

        with col:

            try:
                poster = fetch_poster(movie_id)

                if poster:
                    st.image(poster, use_container_width=True)
                else:
                    st.write("Poster unavailable")

            except requests.RequestException:
                st.write("Could not load poster")

            st.markdown(f"**{movie_name}**")