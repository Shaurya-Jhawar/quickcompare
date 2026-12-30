# 🛒 QuickCompare: Blinkit vs Instamart

Type in a basket (say, a Red Bull, a Dairy Milk and a pack of Lay's) and see **which app gives the lower final bill**, delivery, handling, small-cart and surge fees included, and whether everything you want is in stock.

Built for one delivery address: **BITS Pilani, K K Birla Goa Campus**.

> 🚧 Work in progress, built step by step as a learning project.

## Planned features

- 🏆 Winner first: "Instamart: ₹212 final, saves ₹18"
- 📋 Item-by-item prices and availability on both apps
- 🧾 Full fee breakdown (delivery, handling, small-cart, surge/rain, GST on fees)
- ⚡ Instant estimate, plus an **exact bill** taken from a real cart on a logged-in account
- 🎟️ Coupons shown separately ("could save ₹X more")
- 📧 Email alert when a login expires

## How it works

Neither Blinkit nor Instamart has a public API. The app drives a real Chromium browser with [Playwright](https://playwright.dev/python/) and calls the same internal endpoints the websites use, from inside the page. That way requests pass the sites' bot protection. Logins are kept in a local browser profile, so an OTP is needed only once.

| Platform | Store serving campus | Search endpoint |
|---|---|---|
| Blinkit | `48969` | `POST /v1/layout/search` |
| Instamart | `1402251` | `POST /api/instamart/search/v2` (login needed) |

## Tech stack

Python · Playwright · FastAPI (planned) · React (planned) · Cloudflare Tunnel (planned)

## Run it

```bash
./setup.sh                      # one time: makes .venv, installs Playwright + Chromium
source .venv/bin/activate
python try_search.py "red bull"
```

## Roadmap

- [x] Confirm both apps deliver to campus and find the serving stores
- [ ] Price search on both platforms (Blinkit ✅, Instamart ⏳)
- [ ] Match the same product across platforms
- [ ] Exact bill from logged-in carts
- [ ] Website and results screen
- [ ] Check queue, rate limit and email alerts
- [ ] Share with friends via Cloudflare Tunnel

## Disclaimer

A personal, educational project. Not affiliated with Blinkit, Zomato/Eternal or Swiggy. Respect each platform's terms of use.
