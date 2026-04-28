from bs4 import BeautifulSoup
import requests
import json

BASE_URL = 'http://quotes.toscrape.com'
PAGE_URL = "/page/{page}/"
page = 1

quotes_data = []
authors_list = []
authors_names = set()

def scrape_authors(authors_url):
    response = requests.get(BASE_URL + authors_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    return {
        "fullname": soup.find("h3", class_="author-title").text.strip(),
        "born_date": soup.find("span", class_="author-born-date").text.strip(),
        "born_location": soup.find("span", class_="author-born-location").text.strip(),
        "description": soup.find("div", class_="author-description").text.strip()
    }

while True:
    response = requests.get(BASE_URL + PAGE_URL.format(page=page))
    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.find_all("div", class_="quote")
    if not quotes:
        break

    for q in quotes:
        text = q.find("span", class_="text").text.strip()
        author = q.find("small", class_="author").text.strip()
        tags = [tag.text for tag in q.find_all("a", class_="tag")]

        quote_data = {
            "tags": tags,
            "author": author,
            "quote": text
        }

        quotes_data.append(quote_data)

        if author not in authors_names:
            authors_names.add(author)
            authors_link = q.find("a")["href"]
            author_data = scrape_authors(authors_link)
            authors_list.append(author_data)

    page += 1

with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(quotes_data, f, ensure_ascii=False, indent=2)

with open("authors.json", "w", encoding="utf-8") as f:
    json.dump(authors_list, f, ensure_ascii=False, indent=2)