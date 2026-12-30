"""One shared, real Chromium browser that the scrapers use.

LESSON: why a real browser instead of plain Python requests?
Blinkit and Swiggy use bot protection (Swiggy sets an 'aws-waf-token' cookie).
Plain scripts often get blocked. A real browser passes those checks, and we
then call the sites' own APIs with fetch() *from inside the page*, so the
requests look exactly like the website's own.

'Persistent context' = the browser saves cookies to PROFILE_DIR, so once you
log in with an OTP you stay logged in across restarts (your Q17 answer).
"""
from playwright.sync_api import sync_playwright

from config import PROFILE_DIR


class Browser:
    def __init__(self, headless: bool = True):
        self._pw = sync_playwright().start()
        self.context = self._pw.chromium.launch_persistent_context(
            PROFILE_DIR,
            headless=headless,
            viewport={"width": 1280, "height": 900},
        )

    def page_for(self, url: str):
        """Return a tab already sitting on `url` (opening one if needed)."""
        for page in self.context.pages:
            if page.url.startswith(url):
                return page
        page = self.context.new_page()
        page.goto(url, wait_until="domcontentloaded")
        return page

    def close(self):
        self.context.close()
        self._pw.stop()
