import argparse
import json
import csv
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from undetected_playwright import Tarnished

def download_html_and_run_javascript(url):
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0"
        )

        Tarnished.apply_stealth(context)
        page = context.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(5000)

        html = page.content()
        browser.close()
        return html


parser = argparse.ArgumentParser(description='Scrape eBay listings')
parser.add_argument('search_term')
parser.add_argument('--num_pages', type=int, default=10)
parser.add_argument('--csv', action='store_true')
args = parser.parse_args()

print(f"Searching eBay for: {args.search_term}")

itemList = []

for pageNumber in range(1, args.num_pages + 1):
    url = f"https://www.ebay.com/sch/i.html?_nkw={args.search_term}&_sacat=0&_from=R40&LH_TitleDesc=0&_pgn={pageNumber}"
    print(f"searching URL: {url}")

    html = download_html_and_run_javascript(url)
    soup = BeautifulSoup(html, 'html.parser')

    list_of_items = soup.select('.s-card.s-card--horizontal')

    for item in list_of_items:
        tempName = item.select_one('.su-styled-text.primary.default')
        if not tempName or "Shop on eBay" in tempName.text:
            continue
        name = tempName.text.strip()

        price = None
        tempPrice = item.select('.s-card__price')
        if tempPrice:
            text = tempPrice[0].text.strip()
            parts = text.replace('$', '').replace(',', '').split()
            for part in parts:
                try:
                    price = int(float(part) * 100)
                    break
                except ValueError:
                    pass

        status = None
        tempStatus = item.select_one('.su-styled-text.secondary.default')
        if tempStatus:
            status = tempStatus.text.strip()

        shipping = None
        free_returns = False
        items_sold = None

        primaryItemDescriptions = item.select_one('.su-card-container__attributes__primary')
        tempList = []
        if primaryItemDescriptions:
            tempList = primaryItemDescriptions.select('.s-card__attribute-row')

        for x in tempList:
            text = x.get_text().strip().lower()

            if "delivery" in text:
                if "free" in text:
                    shipping = 0
                else:
                    words = text.replace('$', '').replace(',', '').split()
                    for word in words:
                        try:
                            shipping = int(float(word) * 100)
                            break
                        except ValueError:
                            pass

            if "free returns" in text:
                free_returns = True

            if "sold" in text:
                tempWords = text.split()
                i = tempWords.index("sold")
                if i > 0 and tempWords[i - 1].isdigit():
                    items_sold = int(tempWords[i - 1])

        itemList.append({
            "name": name,
            "price": price,
            "status": status,
            "shipping": shipping,
            "free_returns": free_returns,
            "items_sold": items_sold
        })

if args.csv:
    filename = args.search_term + '.csv'
    fieldnames = ['name', 'price', 'status', 'shipping', 'free_returns', 'items_sold']
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(itemList)
    print("Saved")
else:
    filename = args.search_term + '.json'
    with open(filename, "w", encoding="utf-8") as jsonfile:
        json.dump(itemList, jsonfile, indent=4, ensure_ascii=False)
    print("Saved")