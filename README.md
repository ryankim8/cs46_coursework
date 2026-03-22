# eBay Listing Scraper

This project scrapes eBay search results and saves the listings to a file in either JSON or CSV format.

The script takes a search term from the command line, loads eBay search result pages, extracts listing information, and stores the data in a structured format.

## What the script does

For each eBay listing, the scraper tries to collect:

- `name` — item name
- `price` — item price in cents as an integer
- `status` — item condition or listing status
- `shipping` — shipping cost in cents as an integer
- `free_returns` — `true` or `false`
- `items_sold` — number of items sold

If a field is missing from a listing, the script still includes the key and uses `null` in JSON.

## Files in this repo

- `ebay-dl.py` — main scraper script
- `README.md` — project documentation
- 3 JSON output example files for: hammer, xbox, light bulb
- 3 CSV output example files for: hammer, xbox, light bulb

## Requirements

This project uses Python and the following libraries:

- `argparse`
- `json`
- `csv`
- `playwright`
- `beautifulsoup4`
- `undetected-playwright`

Install the required packages with:

```
$ pip install beautifulsoup4 playwright undetected-playwright
$ playwright install
```

## How to run
Run the scraper with a search term:

```bash
python ebay-dl.py hammer
```

Run the scraper with a search term that contains spaces:

```bash
python ebay-dl.py "light bulb"
```

Choose how many pages to scrape:

```bash
python ebay-dl.py "light bulb" --num_pages 10
```

Save the output as CSV instead of JSON (Default save as JSON):

```bash
python ebay-dl.py "light bulb" --csv
```

## Example commands used for this project

These are 3 example commands that generate the required JSON output files:

```bash
python ebay-dl.py hammer
python ebay-dl.py xbox
python ebay-dl.py "light bulb"
```

These are 3 example commands that generate CSV output files:

```bash
python ebay-dl.py hammer --csv
python ebay-dl.py xbox --csv
python ebay-dl.py "light bulb" --csv
```

## Output files

If you run:

```bash
python ebay-dl.py hammer
```

the script will create:

```text
hammer.json
```

If you run:

```bash
python ebay-dl.py hammer --csv
```

the script will create:

```text
hammer.csv
```

If the file already exists, it will be overwritten with the new results.

## How it works

The script follows these steps:

1. Reads the search term from the command line using `argparse`
2. Builds the eBay search URL
3. Loads the webpage and rendered HTML
4. Uses `BeautifulSoup` to find all listing cards
5. Extracts relevant listing fields
6. Saves the results to a JSON or CSV file

## Notes

* Prices and shipping are stored in cents as integers
* Free shipping is stored as `0`
* `free_returns` is stored as a boolean
* Missing values are stored as `null` in JSON
* Search terms with spaces should be wrapped in quotes

## Course project link

[Course Project Link](https://github.com/mikeizbicki/cmc-csci040/tree/2026spring/project_02_webscraping)


