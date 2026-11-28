import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import logging
import time

# Website settings
BASE_URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CodeAlphaStudentProject/1.0)"
}

# Show progress and errors
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def scrape_books():
    books = []
    page_url = BASE_URL

    with requests.Session() as session:
        session.headers.update(HEADERS)

        while page_url:
            try:
                response = session.get(page_url, timeout=20)
                response.raise_for_status()

            except requests.RequestException as error:
                logging.error("Could not load page: %s", error)
                break

            soup = BeautifulSoup(response.text, "html.parser")
            book_items = soup.select("article.product_pod")

            if not book_items:
                logging.warning("No books found on this page.")
                break

            for book in book_items:
                try:
                    title = book.select_one("h3 a")["title"]
                    price_text = book.select_one(".price_color").get_text(strip=True)
                    rating_classes = book.select_one(".star-rating")["class"]
                    rating_word = next(
                        word for word in rating_classes if word != "star-rating"
                    )
                    availability = book.select_one(
                        ".availability"
                    ).get_text(" ", strip=True)

                    book_link = urljoin(
                        response.url,
                        book.select_one("h3 a")["href"]
                    )

                    books.append({
                        "Title": title,
                        "Price": price_text,
                        "Rating": rating_word,
                        "Availability": availability,
                        "Book URL": book_link
                    })

                except (AttributeError, KeyError, StopIteration, TypeError) as error:
                    logging.warning("Skipped an incomplete book record: %s", error)

            logging.info("Collected %s books so far.", len(books))

            next_button = soup.select_one("li.next a")

            if next_button:
                page_url = urljoin(response.url, next_button["href"])
                time.sleep(0.5)
            else:
                page_url = None

    return books


def main():
    logging.info("Starting CodeAlpha Web Scraping Project.")

    books = scrape_books()

    if not books:
        logging.error("No books were collected. No CSV file was created.")
        return

    df = pd.DataFrame(books)

    df.drop_duplicates(subset=["Book URL"], inplace=True)

    df["Price"] = (
    df["Price"]
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.strip()
    .pipe(pd.to_numeric, errors="coerce")
)

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    df["Rating"] = df["Rating"].map(rating_map).astype("Int64")

    df.to_csv("data/books_data.csv", index=False)

    logging.info("Scraping completed successfully.")
    logging.info("Total unique books saved: %s", len(df))
    logging.info("Output file: books_data.csv")

    print("\nFirst five books:")
    print(df.head().to_string(index=False))

    print("\nAverage book price: £{:.2f}".format(df["Price"].mean()))
    print("Average book rating: {:.2f}/5".format(df["Rating"].mean()))


if __name__ == "__main__":
    main()