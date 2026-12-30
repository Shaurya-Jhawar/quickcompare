"""Step 2 test: search Blinkit from the command line.

Run:   python try_search.py "red bull"
"""
import sys

from browser import Browser
from scrapers import blinkit


def main():
    query = " ".join(sys.argv[1:]) or "red bull"
    browser = Browser(headless=True)
    try:
        for p in blinkit.search(browser, query):
            stock = "in stock" if p["in_stock"] else "SOLD OUT"
            mrp = f" (MRP ₹{p['mrp']})" if p["mrp"] != p["price"] else ""
            print(f"₹{p['price']:>5}{mrp:<14} {p['name']} [{p['size']}] - {stock}")
    finally:
        browser.close()


if __name__ == "__main__":
    main()
