import os
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import matplotlib.pyplot as plt

app = FastAPI()

df = pd.read_csv(r"C:\Users\Gaurav\AppData\Local\Temp\netflix_titles.csv")


class NetflixData(BaseModel):
    title: str
    type: str
    country: str
    release_year: int

@app.post('/Data')
def movieData(data: NetflixData):
    return {
        "Message": "Movie added successfully",
        "data": data
    }

@app.get('/')
def home():
    return {
        "message": "Netflix Data Analysis app",
        "total_records": len(df)
    }

@app.get('/Movies')
def Movies():
    return df[df['types'] == 'movie'].to_dict(orient='records')

@app.get('/TVShows')
def TVShows():
    return df[df['types'] == 'TV Show'].to_dict(orients='records')

@app.get('/top-countries')
def top_countries():
    data = (
        df['country']
        .dropna()
        .str.split()
        .explode()
        .value_counts()
        .head(10)
    )

    return data.to_dict()

@app.get('/top-genres')
def top_genres():
    data = (
        df["listed_in"]
        .str.split(", ")
        .explode()
        .value_couunts()
        .head(10)
    )

    return data.to_dict()


@app.get('/movie/{title}')
def get_movie(title: str):
    try:
        movie = df[df[['title'].str.lower() == title.lower()]]


        if movie.empty:
            raise HTTPException(
                status_code=404,
                detail="Movie not found"
            )
        
        return movie.to_dict(orient="records")
    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    