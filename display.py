# display

def display_albums(result):
    """
    Nicely print album search results.
    """
    if not result or "albums" not in result:
        print("No albums found.")
        return

    for album in result['albums']['items']:
        name = album['name']
        artists = ', '.join([a['name'] for a in album['artists']])
        release = album['release_date']
        link = album['external_urls']['spotify']

        print(f"Name: {name}")
        print(f"Artist: {artists}")
        print(f"Release: {release}")
        print(f"Link: {link}\n")

def display_recommendations(recommendations):
    """
    Nicely print recommended tracks.
    """
    if not recommendations:
        print("No recommendations available.")
        return
    
    print("\nRecommended Tracks:")
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec['track']} by {rec['artist']} - Preview: {rec['preview_url']}")