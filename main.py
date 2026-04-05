from spotify_auth import get_access_token
from recommendation import get_seed_track, get_recommendations
from display import display_albums
import requests
import base64


# --- Album search function (Option 1) ---
def search_album(query, limit=5):
    CLIENT_ID = "YOUR_CLIENT_ID"
    CLIENT_SECRET = "YOUR_CLIENT_SECRET"

    auth_string = f"{CLIENT_ID}:{CLIENT_SECRET}"
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = base64.b64encode(auth_bytes).decode("utf-8")

    url = "https://accounts.spotify.com/api/token"
    headers = {"Authorization": f"Basic {auth_base64}"}
    data = {"grant_type": "client_credentials"}

    response = requests.post(url, headers=headers, data=data)
    token = response.json()["access_token"]

    search_url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"q": query, "type": "album", "limit": limit}

    response = requests.get(search_url, headers=headers, params=params)
    return response.json()


def main():
    print("=== AI Music Recommendation System ===")
    print("1. Search Albums")
    print("2. Get AI Recommendations")

    choice = input("Enter 1 or 2: ")

    # --- OPTION 1 ---
    if choice == "1":
        query = input("Enter artist or album: ")
        result = search_album(query)
        display_albums(result)

    # --- OPTION 2 ---
    elif choice == "2":
        access_token = get_access_token()

        names = input("Enter track names (comma-separated): ").split(",")
        names = [n.strip() for n in names]

        seed_tracks = []

        for name in names:
            track_id = get_seed_track(name, access_token)
            if track_id:
                seed_tracks.append(track_id)
            else:
                print(f"Could not find: {name}")

        if not seed_tracks:
            print("No valid tracks found.")
            return

        recommendations = get_recommendations(seed_tracks, access_token)

        print("\n=== Recommendations ===\n")
        for i, track in enumerate(recommendations, 1):
            artists = ", ".join([a["name"] for a in track["artists"]])
            print(f"{i}. {track['name']} - {artists}")

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()