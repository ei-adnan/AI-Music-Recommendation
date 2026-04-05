# spotify_auth.py
import requests
import base64
import webbrowser
from urllib.parse import urlencode, urlparse, parse_qs
from http.server import HTTPServer, BaseHTTPRequestHandler

# --- Your Spotify App credentials ---
CLIENT_ID = "78ce9ba1d1d342eeaf32bae407368bc8"
CLIENT_SECRET = "76069886531e4ce2a7538ac11005d2b4"
REDIRECT_URI = "https://transarctic-gaynell-scarcely.ngrok-free.dev/callback"  # ngrok HTTPS URL
SCOPE = "user-top-read playlist-modify-public"  # example scopes

AUTH_URL = "https://accounts.spotify.com/authorize"
TOKEN_URL = "https://accounts.spotify.com/api/token"


# ================= Album Search (Client Credentials) =================
def search_album(query, limit=5):
    """
    Search for albums by artist or album name using client credentials.
    Returns JSON response.
    """
    # Get token
    auth_string = f"{CLIENT_ID}:{CLIENT_SECRET}"
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = base64.b64encode(auth_bytes).decode("utf-8")
    url = "https://accounts.spotify.com/api/token"
    headers = {"Authorization": f"Basic {auth_base64}"}
    data = {"grant_type": "client_credentials"}
    response = requests.post(url, headers=headers, data=data)
    if response.status_code != 200:
        raise Exception(f"Failed to get token: {response.text}")
    token = response.json()["access_token"]

    # Search albums
    search_url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"q": query, "type": "album", "limit": limit}
    response = requests.get(search_url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"Spotify API error: {response.text}")
    return response.json()


# ================= Automatic User Authorization (Auth Code Flow) =================
def get_auth_url():
    """
    Build Spotify authorization URL for user login.
    """
    params = {
        "client_id": CLIENT_ID,
        "response_type": "code",
        "redirect_uri": REDIRECT_URI,
        "scope": SCOPE,
    }
    return f"{AUTH_URL}?{urlencode(params)}"


def get_access_token(auth_code):
    """
    Exchange authorization code for access token.
    """
    data = {
        "grant_type": "authorization_code",
        "code": auth_code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
    }
    response = requests.post(TOKEN_URL, data=data)
    if response.status_code != 200:
        raise Exception(f"Failed to get access token: {response.text}")
    return response.json()


# --- HTTP server to automatically capture auth code ---
class AuthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = urlparse(self.path).query
        params = parse_qs(query)
        if "code" in params:
            self.server.auth_code = params["code"][0]
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"Authorization successful! You can close this window.")
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Authorization failed.")


def prompt_user_for_auth_code():
    auth_url = get_auth_url()

    # Start server FIRST
    server_address = ("localhost", 8888)
    httpd = HTTPServer(server_address, AuthHandler)

    print("Opening Spotify login...")
    webbrowser.open(auth_url)

    print("Waiting for Spotify authorization...")
    httpd.handle_request()

    return httpd.auth_code