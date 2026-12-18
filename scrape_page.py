import requests
from bs4 import BeautifulSoup

URL = "https://beminimalist.co/collections/best-sellers/products/vitamin-b5-10-moisturizer"
headers = {"User-Agent": "Mozilla/5.0"}

resp = requests.get(URL, headers=headers, timeout=15)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
for tag in soup(["script", "style", "nav", "footer"]):
    tag.decompose()

text = " ".join(soup.get_text(separator=" ").split())
print("Characters scraped:", len(text))
print(text[:1500])

with open("page_text.txt", "w", encoding="utf-8") as f:
    f.write(text)