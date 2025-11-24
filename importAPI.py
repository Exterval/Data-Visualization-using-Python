import requests
import os
from dotenv import load_dotenv


url = "https://api.themoviedb.org/3/movie/popular?language=en-US&page=1"
load_dotenv('process.env')

# HIDE IN .env PLS
API_KEY = os.getenv('API_KEY')
# HIDE IN .env PLS

year = 2020

header_api = {
            "accept": "application/json",
            "Authorization": f"Bearer {API_KEY}"
        }

def get_API():
    return header_api

def get_data():
    movie_list = []
    for year in range(2020, 2026):
        header2 = {
            'primary_release_year': str(year) # convert year to string for data type
        }
        headers = {**header_api, **header2} # append required API headers for security
        print(year)
        response = requests.get(url, headers=headers)
        print(response.status_code)
        data = response.json()

        for movie in data.get("results", []):
            movie_list.append({
                'title': movie['title'],
                'year': year,
                'genre_ids': movie['genre_ids'],
                'vote_average': movie['vote_average'],
                'vote_count': movie['vote_count'],
                'popularity': movie['popularity']
            })

    return movie_list

    

