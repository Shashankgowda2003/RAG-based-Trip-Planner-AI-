import requests
from bs4 import BeautifulSoup

def fetch_travel_info(destination):
    """Fetch real travel-related info from Wikipedia (or blogs)."""
    try:
        url = f"https://en.wikipedia.org/wiki/{destination}"
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")
        text = " ".join(p.get_text() for p in paragraphs[:5])  # take first 5 paragraphs
        return text.strip()
    except Exception as e:
        return f"Could not fetch travel info. Error: {str(e)}"
