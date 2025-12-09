from fastapi import FastAPI
import csv
app=FastAPI()
class Movie:
    def __init__(self, movie_id, title, genres):
        self.id = movie_id
        self.title = title
        self.genres = genres
@app.get("/movies")
def get_movies():
    results=[]
    with open('movies.csv', encoding='utf-8') as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            movie=Movie(row[0], row[1], row[2])
            results.append(movie.__dict__)
    return results
class Link:
    def __init__(self, movieid,imdbid,tmdbid):
        self.id = movieid
        self.imbid = imdbid
        self.tmdbid = tmdbid
@app.get("/links")
def get_links():
    results=[]
    with open('links.csv', encoding='utf-8') as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            link=Link(row[0], row[1], row[2])
            results.append(link.__dict__)
    return results
class Rating:
    def __init__(self, userid,movieid,rating,timestamp):
        self.id = userid
        self.movieid = movieid
        self.rating = rating
        self.timestamp = timestamp
@app.get("/ratings")
def get_ratings():
    results=[]
    with open('ratings.csv', encoding='utf-8') as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            rating=Rating(row[0], row[1], row[2], row[3])
            results.append(rating.__dict__)
    return results
class Tag:
    def __init__(self, userid,movieid,tag,timestamp):
        self.id = userid
        self.movieid = movieid
        self.tag = tag
        self.timestamp = timestamp
@app.get("/tags")
def get_tags():
    results=[]
    with open('tags.csv', encoding='utf-8') as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            tag=Tag(row[0], row[1], row[2], row[3])
            results.append(tag.__dict__)
    return results

