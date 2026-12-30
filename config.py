"""Settings that never change for this app: everything is delivered to BITS Goa.

LESSON: keeping constants in one file means if the address ever changes,
you edit one line instead of hunting through the code.
"""

CAMPUS_LAT = 15.3882078
CAMPUS_LON = 73.8746771
CAMPUS_ADDRESS = "NH-17B, Zuarinagar, Chicalim, Goa 403726, India"

# Found in step 1 by watching each site's network requests.
BLINKIT_STORE_ID = "48969"
INSTAMART_STORE_ID = "1402251"

# Where the browser keeps its cookies/logins between runs (stays on your Mac).
PROFILE_DIR = "browser_profile"
