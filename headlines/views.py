
from django.shortcuts import render
import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = "https://www.bbc.com/news"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    headlines = []

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        
        # get both h2 and h3 tags
        tags = soup.select("h2, h3")
        headlines = [tag.get_text(strip=True) for tag in tags if tag.get_text(strip=True)]

    return headlines[:15] 

def home(request):
    headlines = scrape_headlines()
    return render(request, "headlines/home.html", {"headlines": headlines})

