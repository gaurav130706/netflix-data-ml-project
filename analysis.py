import os
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Gaurav\AppData\Local\Temp\netflix_titles.csv")
print(df)

#check the datasets
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())

#understand the datasets
print(df["type"].value_counts())
print(df.isnull().sum())
print(df['release_year'].min())
print(df['release_year'].max())


#clean the file
print(df["director"] == df["director"].fillna("unknwon"))
print(df["cast"] == df["cast"].fillna("unknown"))

#practice filtering
print(df['type'] == "movie")
print(df['type'] == "TV Show")
print(df['release_year'] > 2018)
print(df['country'] == 'India')
print(df['country'] == 'United State')
print(df['director'] == 'Christopher Nolan')
x = df[
    (df['type'] == "TV Shows") &
    (df['country'] == "japan")
]
print(x)


#Data Analysis
print(df["country"].value_counts().head(10))
print(df['director'].value_counts().head(10))
print(df['rating'].value_counts().head(10))


#Create visulization Chart 1
plt.figure(figsize=(10, 6))
top_countries = (df["country"].dropna().value_counts().head(10))
top_countries.plot(kind="bar")

plt.title("TOp 10 countries basis of movies")
plt.xlabel("Country")
plt.ylabel("Show/Movies")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("chart.png")
plt.show()

#2nd Chart
content = df['type'].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(content,
        labels=content.index,
        autopct="%1.1f%%",
        startangle=90,
        shadow=True
)

plt.savefig("Graph.png")
plt.plot("Movie vs shows")
plt.show()

#3RD chart
plt.figure(figsize=(10, 6))

plt.hist(df["release_year"],
         bins=30,
         edgecolor='black'
)
plt.title("Release your distibution")
plt.xlabel("releases Year")
plt.ylabel("number of tv")

plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.savefig("hist.png")
plt.show()

