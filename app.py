import streamlit as st
import pandas as pd
import numpy as np
st.title("Welcome ! Select Your Favourites")
data=pd.DataFrame({
    "Movies":["Inception","The Dark Knight","Interstellar","Pulp Fiction","The Shawshank Redemption","The Godfather","The Matrix","Forrest Gump","Fight Club","The Lord of the Rings"],
    "Ratings":[8.8,9.0,8.6,8.9,9.3,9.2,8.7,8.8,8.8,8.9]
})
st.subheader("Movie List")
st.dataframe(data)
My_movie=st.text_input("Enter Your Favourite Movie")
if st.button("Submit"):
    if My_movie in data.values:
        st.success(f"You have selected {My_movie} as your favourite movie!")
        st.write(My_movie)
    else:
        st.error("Movie not found in the list. Please try again.")

