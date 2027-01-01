import pickle

from huggingface_hub import hf_hub_download
import pickle

model_path = hf_hub_download(
    repo_id="rajeev4u/movie-recommender-data",
    filename="similarity.pkl"
)

similarity = pickle.load(open(model_path, 'rb'))

movies = pickle.load(open('movies.pkl', 'rb'))

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in movie_list:

        movie_id = movies.iloc[i[0]].id
        movie_name = movies.iloc[i[0]].title

        recommendations.append((movie_id, movie_name))

    return recommendations