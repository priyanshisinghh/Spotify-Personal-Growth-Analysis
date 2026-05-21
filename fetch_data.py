import spotipy #spotify API
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv #reading .env file
import os #gets computer environment variables
import pandas as pd

load_dotenv() #looks at .env file

#logging in
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
    redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
    scope="user-top-read user-read-recently-played user-library-read"
))

# Fetch your top 50 tracks from last 6ish months
print("Fetching your top tracks...")
top_tracks = sp.current_user_top_tracks(limit=50, time_range="medium_term")

#getting cleaner file form the messy JSON blob spotify returns
tracks_data = []
for track in top_tracks['items']:
    tracks_data.append({
        'name': track['name'],
        'artist': track['artists'][0]['name'],
        'popularity': track['popularity'],
        'id': track['id']
    })

df = pd.DataFrame(tracks_data)
print(df.head())
print(f"\nFetched {len(df)} tracks!")