import requests

API_KEY = "2475aa1e0bf47d27cfbc62829807ecf7"
BASE_URL = "https://api.themoviedb.org/3"

def safe_request(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json().get("results", [])
    except Exception as e:
        print("TMDB blocked or unavailable:", e)
        return []   # 🔥 NEVER crash app

def get_trending():
    url = f"{BASE_URL}/trending/movie/week?api_key={API_KEY}"
    return safe_request(url)

def get_top_rated():
    url = f"{BASE_URL}/movie/top_rated?api_key={API_KEY}"
    return safe_request(url)