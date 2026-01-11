import requests
from app.config import NEWS_API_URL, NEWS_API_KEY

def fetch_news():
    params = {
        "category": "business",
        "language": "en",
        "apiKey": NEWS_API_KEY,
        "pageSize": 5
    }
    res = requests.get(NEWS_API_URL, params=params)
    return res.json().get("articles", [])
