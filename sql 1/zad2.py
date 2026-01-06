from fastapi import FastAPI
import pandas as pd
from sqlalchemy import create_engine
app = FastAPI()
engine= create_engine ('sqlite:///filmy.db')
@app.get("/")
def home():
    return {"message":"Wejdz na /movies, /links,/ratings,/ tags"}
@app.get("/movies")
def get_movies():
    df = pd.read_sql ('SELECT * FROM movies', engine)
    return df.to_dict(orient='records')
@app.get("/links")
def get_links():
    df = pd.read_sql ('SELECT * FROM links', engine)
    return df.to_dict(orient='records')
@app.get("/ratings")
def get_ratings():
    df = pd.read_sql ('SELECT * FROM ratings', engine)
    return df.to_dict(orient='records')
@app.get("/tags")
def get_tags():
    df = pd.read_sql ('SELECT * FROM tags', engine)
    return df.to_dict(orient='records')
