import requests
from bs4 import BeautifulSoup
import json
import time

BASE_URL = "http://quotes.toscrape.com"


def get_soup(url):
    """Download HTML and convert to BeautifulSoup"""
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def scrape_quotes():
    """Scrape all quotes from all pages"""
    quotes = []
    authors_links = set()

    page = 1
    while True:
        print(f"📄 Scraping page {page}...")
        soup = get_soup(f"{BASE_URL}/page/{page}/")

        quote_blocks = soup.select(".quote")
        if not quote_blocks:
            break

        for q in quote_blocks:
            text = q.select_one(".text").get_text()
            author = q.select_one(".author").get_text()
            tags = [t.get_text() for t in q.select(".tags .tag")]

            author_url = BASE_URL + q.select_one("a")["href"]
            authors_links.add(author_url)

            quotes.append({
                "tags": tags,
                "author": author,
                "quote": text
            })

        page += 1
        time.sleep(0.2)

    return quotes, authors_links


def scrape_author(author_url):
    """Scrape a single author page"""
    soup = get_soup(author_url)

    fullname = soup.select_one(".author-title").get_text().strip()
    born_date = soup.select_one(".author-born-date").get_text().strip()
    born_location = soup.select_one(".author-born-location").get_text().strip()
    description = soup.select_one(".author-description").get_text().strip()

    return {
        "fullname": fullname,
        "born_date": born_date,
        "born_location": born_location,
        "description": description
    }


def scrape_authors(author_links):
    """Scrape all authors"""
    authors = []
    for link in author_links:
        print(f" Scraping author page: {link}")
        authors.append(scrape_author(link))
        time.sleep(0.2)
    return authors


if __name__ == "__main__":
    print("=== START SCRAPING ===")
    quotes, author_links = scrape_quotes()

    print("\n=== SCRAPING AUTHORS ===")
    authors = scrape_authors(author_links)


    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)

    with open("authors.json", "w", encoding="utf-8") as f:
        json.dump(authors, f, indent=2, ensure_ascii=False)

    print("\nFiles created.")

