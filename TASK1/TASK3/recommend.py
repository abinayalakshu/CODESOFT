import streamlit as st

st.title("Simple Recommendation System ")

st.write("Select what you like:")

option = st.selectbox(
    "Choose a category",
    ["Action", "Comedy", "Romance"]
)

if st.button("Show Suggestions"):

    if option == "Action":
        st.write(" Recommended Movies:")
        st.write("- Jana Nayagan ")
        st.write("- vijay")
        st.write("- emotional dad/daughter")

    elif option == "Comedy":
        st.write(" Recommended Movies:")
        st.write("- ninja Hadori")
        st.write("- The Mask")
        st.write("- Home")

    elif option == "Romance":
        st.write(" Recommended Movies:")
        st.write("- WithLove")
        st.write("- The Notebook")
        st.write("- love")