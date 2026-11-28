# 📚 Book Data Web Scraper

## Project Overview

This project is developed as part of my CodeAlpha Web Scraping Internship. It extracts book information from the practice website **Books to Scrape** and stores the collected data in a CSV file for further analysis.

## Objectives

* Extract book details from a website.
* Collect data across multiple catalogue pages.
* Clean and organize the collected information.
* Save the results in CSV format for analysis.

## Technologies Used

* **Python** — Programming language
* **Requests** — Fetching webpage content
* **BeautifulSoup** — Extracting information from HTML
* **Pandas** — Cleaning and storing data

## Data Collected

The scraper collects the following information:

* Book Title
* Price
* Star Rating
* Availability
* Book URL

## Project Structure

```text
CodeAlpha_WebScraping/
├── data/
│   └── books_data.csv
├── web_scraper.py
└── README.md
```

## Output

The extracted information is saved in `data/books_data.csv`.

The script also calculates the average book price and average rating from the collected data.

## How to Run

1. Install the required libraries:

   ```bash
   pip install requests beautifulsoup4 pandas
   ```
2. Run the Python script:

   ```bash
   python web_scraper.py
   ```

## Learning Outcomes

* Practiced web scraping using Python.
* Learned to parse HTML with BeautifulSoup.
* Used Pandas to clean and organize data.
* Exported structured data to a CSV file.

## Website Used

[Books to Scrape](https://books.toscrape.com/)

## Internship

**CodeAlpha — Web Scraping Internship**
