"""One-time Instamart login + recording how its search API works.

Run:   python login_instamart.py

LESSON: Instamart's search only works when logged in, so we can't study it
from outside. This script opens a *visible* browser using our saved profile.
You log in with your OTP once; the cookies are stored in browser_profile/
(never uploaded to GitHub - see .gitignore). Then it runs one search and
records the request + response so we can write the scraper from real data.
"""
import json
from pathlib import Path

from browser import Browser

SEARCH_URL = "https://www.swiggy.com/instamart/search?query=red%20bull"
OUT = Path("debug/instamart_search.json")


def main():
    browser = Browser(headless=False)
    page = browser.page_for("https://www.swiggy.com/instamart")
    print("\n👉 In the Chrome window that just opened:")
    print("   1. Click 'Sign in' and log in with your phone number + OTP")
    print("   2. Set the location to 'BITS Pilani K K Birla Goa Campus' and confirm")
    input("\nPress Enter here once both are done... ")

    captured = []

    def on_response(resp):
        if "/api/instamart/search" in resp.url:
            req = resp.request
            try:
                body = resp.text()
            except Exception:
                body = ""
            captured.append({
                "method": req.method,
                "url": resp.url,
                "status": resp.status,
                # cookies/auth are left out on purpose: they're your login secrets
                "request_headers": {k: v for k, v in req.headers.items()
                                    if k.lower() not in ("cookie", "authorization")},
                "request_body": req.post_data,
                "response_body": body,
            })

    page.on("response", on_response)
    page.goto(SEARCH_URL, wait_until="domcontentloaded")
    page.wait_for_timeout(8000)

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(captured, indent=2, ensure_ascii=False))
    ok = [c for c in captured if c["status"] == 200]
    print(f"\nRecorded {len(captured)} search request(s), {len(ok)} successful -> {OUT}")
    if not ok:
        print("⚠️  No successful search. Are you logged in and is the location set?")
    browser.close()


if __name__ == "__main__":
    main()
