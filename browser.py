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

# LESSON: every browser sends a "User-Agent" saying what it is. Headless
# Playwright says "HeadlessChrome", which bot protection blocks on sight.
# We send the same string normal Chrome on a Mac sends.
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


class Browser:
    def __init__(self, headless: bool = True):
        self._pw = sync_playwright().start()
        self.context = self._pw.chromium.launch_persistent_context(
            PROFILE_DIR,
            headless=headless,
            channel="chromium",  # full Chromium (new headless mode), not the stripped "headless shell"
            user_agent=USER_AGENT,
            locale="en-IN",
            timezone_id="Asia/Kolkata",
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"],  # hides the "I'm automated" flag
        )

    def page_for(self, url: str):
        """Return a tab already sitting on `url` (opening one if needed)."""
        for page in self.context.pages:
            if page.url.startswith(url):
                return page
        page = self.context.new_page()
        page.goto(url, wait_until="domcontentloaded")
        try:  # let the site finish its own startup requests (sets its cookies)
            page.wait_for_load_state("networkidle", timeout=10_000)
        except Exception:
            pass
        return page

    def close(self):
        self.context.close()
        self._pw.stop()
