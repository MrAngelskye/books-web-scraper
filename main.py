import requests
import pandas as pd
import json
from bs4 import BeautifulSoup

n = 1
all_data = []

while True:
    url = f"http://books.toscrape.com/catalogue/page-{n}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", {"class" : "product_pod"})
    next_page_of = soup.find("li", {"class" : "current"})

    if next_page_of:
        text = next_page_of.get_text(strip=True)
        result = text[10:]
        result = int(result)
        print(n)

    for book in books:
        title = book.find("h3").find("a").get("title")
        price = book.find("p", {"class" : "price_color"}).text.replace("Â£","")

        all_data.append({
            "books" : title,
            "price" : price
        })

    n += 1
    if n > result:
        break

with open("books.json", "w", encoding="utf-8") as books_json_file:
    json.dump(all_data, books_json_file, ensure_ascii=False, indent=2)
books_pd = pd.read_json("books.json").to_csv("books.csv", index=False)
