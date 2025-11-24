import importAPI as movies
import pandas as pd
import requests
from matplotlib import pyplot as plt
import numpy as np

genre_url = "https://api.themoviedb.org/3/genre/movie/list?language=en"    

# POPULAR MOVIE GENRES IN THE 21st CENTURY(so far)
# get TMDb API necessary data
movies_data = movies.get_data()
movies_tbl = pd.DataFrame(movies_data)
print(movies_tbl.head())

# use formula vote_average * log1p(vote_count) to get popularity
movies_tbl['popularity_score'] = movies_tbl['vote_average'] * np.log1p(movies_tbl['vote_count']) 

trend = (
    movies_tbl.explode('genre_ids').groupby(['year', 'genre_ids'])['popularity_score'].mean().reset_index()
)

# print(trend.head())

# Get the genres from TMDB API
genres_resp = requests.get(genre_url, headers=movies.get_API()).json()
genres = genres_resp['genres']

# map into dictionary
genre_map = {g['id']: g['name'] for g in genres}
trend['genre'] = trend['genre_ids'].map(genre_map)

# Find the year where each genre was most popular
genre_peak_years = (
    trend.sort_values('popularity_score', ascending=False)
    .groupby('genre').first()
    .reset_index()[['genre', 'year', 'popularity_score']]
    .sort_values('year', ascending=True) 
)

# Get the most popular genre in each year
most_popular_genres = genre_peak_years.loc[genre_peak_years.groupby('year')['popularity_score'].idxmax()]

# Plot values
# Plot using for loop to label each genre smh
plt.plot(most_popular_genres['year'], most_popular_genres['popularity_score'], marker='o')

# Label each point with its genre
for i, row in most_popular_genres.iterrows():
    plt.text(
        row['year'],                      
        row['popularity_score'] + 1,     
        row['genre'],                     
        ha='center',                      
        fontsize=8,                       
        color='black'
    )
    
plt.xlabel("Year")
plt.ylabel("Weighted Popularity Score")
plt.title('Most Popular Movie Genres of the 21st Century')
plt.show()