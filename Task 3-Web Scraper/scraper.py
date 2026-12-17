import requests
import csv
import time
import urllib.robotparser
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from pathlib import Path

BASE_URL = "https://books.toscrape.com/"
OUTPUT_FILE = Path(__file__).with_name("books_data.csv")
MAX_PAGES = 2

HEADERS = {
    "User-Agent": "StudentLearningScraper/1.0"
}


def check_robots_permission(url):
    """Check whether scraping is allowed by robots.txt."""

    robots = urllib.robotparser.RobotFileParser()
    robots.set_url(urljoin(BASE_URL, "robots.txt"))

    try:
        robots.read()
        return robots.can_fetch(HEADERS["User-Agent"], url)
    except Exception as error:
        print(f"Could not check robots.txt: {error}")
        return False


def scrape_books():

    all_books = []
    current_url = BASE_URL

    session = requests.Session()
    session.headers.update(HEADERS)

    for page_number in range(1, MAX_PAGES + 1):

        print(f"\nScraping page {page_number}...")

        if not check_robots_permission(current_url):
            print("Scraping is not allowed by robots.txt.")
            break

        try:
            response = session.get(current_url, timeout=15)
            response.raise_for_status()

        except requests.exceptions.RequestException as error:
            print(f"HTTP/Request Error: {error}")
            break

        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.select("article.product_pod")

        if not books:
            print("No book records found on this page.")
            break

        for book in books:

            title_tag = book.select_one("h3 a")
            price_tag = book.select_one(".price_color")
            rating_tag = book.select_one(".star-rating")

            if not title_tag or not price_tag or not rating_tag:
                print("Skipping a book because some fields are missing.")
                continue

            title = title_tag.get("title", "").strip()
            price = price_tag.get_text(strip=True)

            rating_classes = rating_tag.get("class", [])
            rating = next(
                (item for item in rating_classes if item != "star-rating"),
                "Not Available"
            )

            book_url = urljoin(
                current_url,
                title_tag.get("href", "")
            )

            all_books.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "URL": book_url
            })

        next_page = soup.select_one("li.next a")

        if not next_page:
            break

        current_url = urljoin(current_url, next_page.get("href"))

        if page_number < MAX_PAGES:
            time.sleep(2)

    session.close()

    return all_books


def save_to_csv(books):

    if not books:
        print("\nNo data available to save.")
        return

    fieldnames = ["Title", "Price", "Rating", "URL"]

    try:
        with open(
            OUTPUT_FILE,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as csvfile:

            writer = csv.DictWriter(
                csvfile,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(books)

        print(f"\nSuccessfully saved {len(books)} books.")
        print(f"CSV File: {OUTPUT_FILE}")

    except OSError as error:
        print(f"File saving error: {error}")


def main():

    print("========== BOOK WEB SCRAPER ==========")

    books = scrape_books()

    save_to_csv(books)

    print("\nScraping process completed!")


if __name__ == "__main__":
    main()
