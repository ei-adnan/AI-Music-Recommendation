# AI Music Recommendation System (Spotify API Integration)

This project is a Python-based AI music recommendation system using the Spotify API. It allows users to:

1. **Search albums** by artist or album name.
2. **Get music recommendations** based on seed tracks (requires Spotify user authorization).

> ⚠️ Note: The Spotify OAuth flow requires setting up a valid redirect URI and using ngrok. The project is a work in progress and demonstrates API integration and AI recommendation logic.

---

## Features

- **Album Search:** Quickly search albums with artist names.
- **AI Recommendations:** Generate track recommendations using Spotify’s recommendation endpoint.
- **Modular Code:** Separate files for authentication, recommendation logic, and display functions.

---

## File Structure

- `main.py` — Main program with user menu (Option 1 & Option 2).  
- `spotify_auth.py` — Handles Spotify API authentication and token retrieval.  
- `recommendation.py` — Functions for seed track lookup and recommendations.  
- `display.py` — Functions for displaying album results.  
- `requirements.txt` — Python dependencies.

---

## How to Run

1. Clone the repository:
```bash
git clone https://github.com/yourusername/AI-Music-Recommendation.git
cd AI-Music