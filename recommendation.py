# recommendation.py
from spotify_auth import get_access_token
import requests

def get_seed_track(track_or_artist_name):
    """
    Search Spotify for a track and return the first track ID.
    """
    token = get_access_token()
    url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"q": track_or_artist_name, "type": "track", "limit": 1}

    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"Spotify API error: {response.text}")

    items = response.json()["tracks"]["items"]
    if not items:
        return None
    return items[0]["id"], items[0]["artists"][0]["id"]  # track_id, artist_id

def get_recommendations(seed_track_ids, seed_artist_ids=None, limit=10):
    """
    Get Spotify recommendations based on seed tracks/artists.
    """
    token = get_access_token()
    url = "https://api.spotify.com/v1/recommendations"
    headers = {"Authorization": f"Bearer {token}"}

    params = {
        "seed_tracks": ",".join(seed_track_ids),
        "limit": limit
    }

    if seed_artist_ids:
        params["seed_artists"] = ",".join(seed_artist_ids)

    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"Spotify API error: {response.text}")

    return response.json()["tracks"]