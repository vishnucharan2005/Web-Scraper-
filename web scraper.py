import requests
responce = requests.get("https://www.bbc.com")
html = responce.text
from bs4 import BeautifulSoup
soup = BeautifulSoup(html, "html.parser")
headlines = soup.find_all("h2")
for h in headlines:
    print(h.get_text(strip=True))
with open("headlines.txt", "w", encoding="utf-8") as file:
    for h in headlines:
        file.write(h.get_text (strip=True) +"\n")