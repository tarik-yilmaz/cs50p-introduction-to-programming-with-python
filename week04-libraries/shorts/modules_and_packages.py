import requests

def get_artists(query, limit):
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/agents/search", {"q": query, "limit": limit}
        )
        response.raise_for_status()
    except requests.HTTPError:
        return []

    content = response.json()
    return [artists["title"] for artists in content["data"]]



import requests

def get_artwork(query, limit):
    try:
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search", {"q": query, "limit": limit}
        )
        response.raise_for_status()
    except requests.HTTPError:
        return []

    content = response.json()
    return [artwork["title"] for artwork in content["data"]]



from museum.artwork import get_artwork
from museum.artists import get_artists


def main():
    artist = input("Artist: ")
    artworks = get_artists(query=artist, limit=3)
    for artwork in artworks:
        print(f"* {artwork}")

main()


