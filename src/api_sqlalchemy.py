# Welcome To My Project APi Sqlalchemy
# In this file, we will create a database with 
# sqlalchemy and perform crud operations in it.

# imports
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker
import api
import pandas as pd

# init DB
engine = create_engine("sqlite:///movies_db.db")
engine.connect()
Base = declarative_base()

# Create Table DB
class ApiMovies(Base):
    __tablename__ = "Movies"

    Id = Column(Integer, primary_key=True)
    Title = Column(String)
    Country = Column(String)
    Year = Column(Integer)
    Imdb_Rating = Column(Float)

    def __init__(self, title, country, year, imdb_rating):
        self.Title = title
        self.Country = country
        self.Year = year
        self.Imdb_Rating = imdb_rating

Base.metadata.create_all(engine)
Session_Local = sessionmaker(bind=engine)
session_local = Session_Local()


# ================ Function Insert Into Movies DB By Api =================
def insert_into_movies_db(movie_id:int):
    movie_info = api.get_movie_info_byid(movie_id)
    if movie_info == None:
        return "Error"
    else:
        title, country, year, imdb_rating = movie_info
        apimovies = ApiMovies(title, country, year, imdb_rating)
        session_local.add(apimovies)
        session_local.commit()

# ================ Function Insert Into Movies DB By Manual ===============
def insert_into_movie_db_manual(title, country, year, imdb_rating):
    add_movie = ApiMovies(title, country, year, imdb_rating)
    session_local.add(add_movie)
    session_local.commit()

# ========================= Function Read All Record =====================
def read_all_record():
        infomovies = session_local.query(ApiMovies).all()
        return pd.DataFrame([
        {
            "Id": movie.Id,
            "Title": movie.Title,
            "Country": movie.Country,
            "Year": movie.Year,
            "Imdb Rating": movie.Imdb_Rating
        }
        for movie in infomovies
    ])


# ====================== Function Select Record Imdb Rating More 9 =====================
def select_movie_imdb_more9():
    info_movies = session_local.query(ApiMovies).filter(ApiMovies.Imdb_Rating >= 9).all()
    if not info_movies:
        return pd.DataFrame()
    else:
        return pd.DataFrame(
            [{
                "Id": movie.Id,
                "Title" : movie.Title,
                "Country" : movie.Country,
                "Year" : movie.Year,
                "Imdb Rating" : movie.Imdb_Rating
            }
            for movie in info_movies 
            ])
# ================ Function Check Id ======================
def check_movieid(movie_id:int):
    check_id = session_local.query(ApiMovies).filter(ApiMovies.Id == movie_id).first()
    if not check_id:
        return False
    else:
        return True
    
# ================ Function Read Record By Id =====================
def read_record_byid(movie_id:int):
    check_id = check_movieid(movie_id)
    if check_id == True:
        info_movie = session_local.query(ApiMovies).filter(ApiMovies.Id == movie_id).first()
        info_movie = pd.DataFrame([{
            "Id" : info_movie.Id,
            "Title" : info_movie.Title,
            "Country" : info_movie.Country,
            "Year" : info_movie.Year,
            "Imdb Rating" : info_movie.Imdb_Rating
        }])
        return info_movie
    elif check_id == False:
        return False

# ================ Function Update Record By Idd ===================
def update_record_byid(movie_id:int, imdb_rating):
    movie = session_local.query(ApiMovies).filter(ApiMovies.Id == movie_id).first()
    movie.Imdb_Rating = imdb_rating
    session_local.commit()

# ================ Function Delete Record By Id ====================
def delete_record_byid(movie_id):
    movie = session_local.query(ApiMovies).filter(ApiMovies.Id == movie_id).first()
    session_local.delete(movie)
    session_local.commit()

