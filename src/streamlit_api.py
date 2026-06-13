# Welcome To My Project APi Sqlalchemy
# In this file, we connect the database and API 
# to the streamlit library to create a web project.

# imports
import streamlit as st
import api_sqlalchemy


st.title("Welcome To Project Sqlalchemy")

# Options
option = st.sidebar.selectbox("Choice Your Option", 
                              ("Insert Into Movies To DB", "Insert Into Movie By Manual", "Read All Movies",  
                               "Read Record By Movie Id", "Movies With a Rating of More Than 9","Update Movie" , "Delete Movie"), 
                              index=None)

# Part Insert Into DB Movies By Api Project
if option == "Insert Into Movies To DB":
    movie_id = st.number_input("Enter Your Id Movie:", value=int())
    if st.button("Add Movie?"):
        result = api_sqlalchemy.insert_into_movies_db(movie_id)
        if result == "Error":
            st.error("Not Found Movie ID")
        else:
            st.success("Add Movies Successfuly")

# Part Insert Into DB Movies by Manual Project
elif option == "Insert Into Movie By Manual":
    title = st.text_input("Enter Your Movie Name:")
    country = st.text_input("Enter Your Movie Country:")
    year = st.number_input("Enter Your Movie Year:", value=int())
    imdb_rating = st.number_input("Enter Your Movie Imdb Rating:", value=float())
    if st.button("Save Movie??"):
        api_sqlalchemy.insert_into_movie_db_manual(title, country, year, imdb_rating)
        st.success("Save Movie Successfuly")
        st.balloons()

# Part Read All DB Records
elif option == "Read All Movies":
    if st.button("Read All Record??"):
        info_movies = api_sqlalchemy.read_all_record()
        st.write(info_movies)

# Part Read Record DB by Id Movie
elif option == "Read Record By Movie Id":
    movie_id = st.number_input("Enter Your Movie Id:", value=int())
    if st.button("Read Movie?"):
        result = api_sqlalchemy.check_movieid(movie_id)
        if result == True:
            movie_info = api_sqlalchemy.read_record_byid(movie_id)
            st.write(movie_info)
        elif result == False:
            st.error("Not Found Movie Id")

# Part Read Movies Rating More Than 9
elif option == "Movies With a Rating of More Than 9":
    if st.button("Top Movies"):
        result = api_sqlalchemy.select_movie_imdb_more9()
        if result.empty:
            st.warning("The Film is not Superior")
        
        else:
            st.write(result)
            

# Part Update Record Db(imdb_rating) by Movie Id 
elif option == "Update Movie":
    movie_id = st.number_input("Enter Your Movie Id:", value=int())
    imdb_rating = st.number_input("Enter Your New Imdb Rating:", value=float())
    if st.button("Update Movie?"):
        check_id = api_sqlalchemy.check_movieid(movie_id)
        if check_id  == True:
            api_sqlalchemy.update_record_byid(movie_id, imdb_rating)
            st.success("Update Movie Successfuly")
        elif check_id == False:
            st.error("Not Found Movie ID")

# Part Delete Record To DB by Movie Id
elif option == "Delete Movie":
    movie_id = st.number_input("Enter Your Id Movie:", value=int())
    if st.button("Delete Movie?"):
        check_id = api_sqlalchemy.check_movieid(movie_id)
        if check_id == True:
            api_sqlalchemy.delete_record_byid(movie_id)
            st.success("Delete Movie Successfuly")
        if check_id == False:
            st.error("Not Found Movie ID")
