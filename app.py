import streamlit as st
import pickle
import pandas as pd
movies_ist = pd.DataFrame(pickle.load(open("movies.pkl",'rb')))
similarity = pickle.load(open("similarity.pkl",'rb'))
movies_titles = movies_ist['title'].tolist()

def recommend(movie):
  movie_index = movies_ist[movies_ist['title'] == movie].index[0]
  distances = similarity[movie_index]
  movie_list = sorted(list(enumerate(distances)),reverse= True,key=lambda x:x[1])[1:6]
  recommening = []
  for i in movie_list:
    recommening.append(movies_ist.iloc[i[0]].title)
  return recommening

st.title('Movie Recommender System')
selected_movie = st.selectbox(
    "Select the movie: ",
     movies_titles)
if st.button("Recommend"):
    recomm = recommend(selected_movie)
    for i in recomm:
            st.write(i)




