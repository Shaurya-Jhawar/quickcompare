"""Blinkit product search.

LESSON: in step 1 we saw the website call
    POST https://blinkit.com/v1/layout/search?q=<query>
with the delivery location in the 'lat' / 'lon' headers. The answer is a list
of "snippets" (UI blocks). Product cards have widget_type
'product_card_snippet_type_2', and each one carries a tidy 'cart_item'
(the data Blinkit itself uses for the Add button). We read that.
"""
import json
from urllib.parse import quote

from config import BLINKIT_STORE_ID, CAMPUS_LAT, CAMPUS_LON

BASE = "https://blinkit.com"

# JavaScript that runs inside the Blinkit tab. `args` comes from Python.
_SEARCH_JS = """
async (args) => {
  const r = await fetch(`/v1/layout/search?q=${args.q}&search_type=type_to_search`, {
    method: 'POST',
    headers: {'content-type': 'application/json', 'lat': args.lat, 'lon': args.lon,
              'app_client': 'consumer_web'},
    body: '{}',
  });
  return {status: r.status, body: await r.text()};
}
"""


def _set_location(browser):
    """Blinkit remembers your location in cookies (we saw gr_1_lat / gr_1_lon in
    step 1). Setting them ourselves = choosing BITS Goa without clicking."""
    cookies = {
        "gr_1_lat": str(CAMPUS_LAT),
        "gr_1_lon": str(CAMPUS_LON),
        "gr_1_locality": "Goa",
    }
    browser.context.add_cookies(
        [{"name": k, "value": v, "domain": "blinkit.com", "path": "/"} for k, v in cookies.items()]
    )


def search(browser, query: str, limit: int = 10) -> list[dict]:
    _set_location(browser)
    page = browser.page_for(BASE)
    res = page.evaluate(_SEARCH_JS, {"q": quote(query), "lat": str(CAMPUS_LAT), "lon": str(CAMPUS_LON)})
    if res["status"] != 200:
        snippet = res["body"][:300].replace("\n", " ")
        raise RuntimeError(f"Blinkit search failed with HTTP {res['status']}: {snippet}")

    snippets = json.loads(res["body"]).get("response", {}).get("snippets", [])
    products = []
    for s in snippets:
        if s.get("widget_type") != "product_card_snippet_type_2":
            continue
        data = s.get("data", {})
        item = data.get("atc_action", {}).get("add_to_cart", {}).get("cart_item", {})
        if not item:
            continue
        products.append({
            "platform": "blinkit",
            "id": str(item["product_id"]),
            "name": item.get("display_name") or item.get("product_name"),
            "brand": item.get("brand"),
            "size": item.get("unit"),
            "price": item.get("price"),
            "mrp": item.get("mrp"),
            "in_stock": not data.get("is_sold_out", False) and (item.get("inventory") or 0) > 0,
            "store_id": str(item.get("merchant_id", BLINKIT_STORE_ID)),
        })
        if len(products) >= limit:
            break
    return products
