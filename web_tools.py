import requests
from bs4 import BeautifulSoup

def fetch_news(keyword):
    # Example: fetch latest news from Google Search (scraping is limited by Google TOS)
    url = f"https://news.google.com/search?q={keyword}"
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, 'html.parser')
    headlines = [a.text for a in soup.find_all('a')][:5]
    return headlines
