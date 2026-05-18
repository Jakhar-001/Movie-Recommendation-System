import streamlit as st 
import pickle
import pandas as pd
import gzip
import requests


# Load movie data
movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

# Load similarity matrix
with gzip.open('similarity.pkl.gz', 'rb') as f:
    similarity = pickle.load(f)

# Function to fetch movie poster from OMDB API
def fetch_poster(movie):
    api = '7b8b5a0c'
    url = f"http://www.omdbapi.com/?t={movie}&apikey={api}"
    response = requests.get(url).json()
    
    return response['Poster']

# Recommendation Function

def recommend(movie):
    
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True,key = lambda x : x[1])[1:6]
    
    recommended_movies = []
    recommended_movies_posters = []
    
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movies.iloc[i[0]].title))
        
    return recommended_movies, recommended_movies_posters


    
# Frontend Title    
 
st.title("Movie Recommender System")

# Dropdown Menu for movie Selection

selected_movie_name = st.selectbox('Select a Movie', movies['title'].values)

# Recommendation Button

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)
    
    cols = st.columns(5)
    
    for name, poster in zip(names,posters):    
        with cols[names.index(name)]:
            st.write(name)
            st.image(poster)
   