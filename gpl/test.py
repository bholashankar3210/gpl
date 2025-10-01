# import requests
# from bs4 import BeautifulSoup
# import pandas as pd
# import re

# # ---------- CONFIG ----------
# USERNAME = "pgupta"
# PASSWORD = "MFb25sHhc2jE"
# LOGIN_URL = "https://gpldesigner.com/my-account/"
# VIP_PAGE_TEMPLATE = "https://gpldesigner.com/vip-download-area/page/{page_num}/"
# START_PAGE = 1
# END_PAGE = 1

# CSV_OUT = "scraped_products.csv"

# # ---------- SESSION & LOGIN ----------
# session = requests.Session()

# # Step 1: Get login page (to fetch cookies + hidden inputs)
# resp = session.get(LOGIN_URL)
# soup = BeautifulSoup(resp.text, "html.parser")

# # Extract hidden fields (like nonce)
# form_data = {tag["name"]: tag.get("value", "") 
#              for tag in soup.find_all("input", {"type": "hidden"}) if tag.has_attr("name")}

# # Add login fields (WooCommerce typical names)
# form_data.update({
#     "username": USERNAME,   # sometimes "log"
#     "password": PASSWORD,   # sometimes "pwd"
#     "rememberme": "forever",
#     "login": "Log in"       # sometimes "wp-submit"
# })

# # Step 2: Post login
# resp = session.post(LOGIN_URL, data=form_data, allow_redirects=True)

# if "logout" in resp.text.lower() or "my-account" in resp.url:
#     print("✅ Login successful!")
# else:
#     print("❌ Login failed. Check field names: maybe it's 'log' and 'pwd' instead of 'username'/'password'.")
#     print("👉 Try swapping 'username'->'log' and 'password'->'pwd' in form_data if it fails.")
#     exit()

# # ---------- SCRAPE VIP PAGES ----------
# all_products = []

# for page_num in range(START_PAGE, END_PAGE + 1):
#     url = VIP_PAGE_TEMPLATE.format(page_num=page_num)
#     print(f"Scraping {url}")
#     resp = session.get(url)
#     if resp.status_code != 200:
#         print(f"Failed to load {url}")
#         continue

#     soup = BeautifulSoup(resp.text, "html.parser")

#     # Replace with the real product wrapper class (e.g. "product-card", "elementor-post", etc.)
#     cards = soup.find_all("div", class_="YOUR_CARD_WRAPPER_CLASS")

#     for card in cards:
#         title = card.find("h2").get_text(strip=True) if card.find("h2") else ""
#         desc = card.find("p").get_text(strip=True) if card.find("p") else ""
#         img = card.find("img")["src"] if card.find("img") else ""
#         author = card.find("a", class_="author")["href"] if card.find("a", class_="author") else ""
#         version = ""
#         text_blob = card.get_text(" ", strip=True)
#         m = re.search(r"Version\s*([0-9]+(?:\.[0-9a-zA-Z\-_\.]+)*)", text_blob, re.I)
#         if m:
#             version = m.group(1)

#         product = {
#             "title": title,
#             "description": desc,
#             "image": img,
#             "author": author,
#             "version": version,
#             "page_url": url
#         }
#         all_products.append(product)

# # ---------- SAVE ----------
# df = pd.DataFrame(all_products)
# df.to_csv(CSV_OUT, index=False, encoding="utf-8-sig")
# print(f"✅ Saved {len(df)} products to {CSV_OUT}")

# import requests
# from bs4 import BeautifulSoup
# import pandas as pd
# import re
# import time

# # ---------- CONFIG ----------
# USERNAME = "pgupta"
# PASSWORD = "MFb25sHhc2jE"
# LOGIN_URL = "https://gpldesigner.com/my-account/"
# VIP_PAGE_TEMPLATE = "https://gpldesigner.com/vip-download-area/page/{page_num}/"
# START_PAGE = 1
# END_PAGE = 3
# CSV_OUT = "scraped_products.csv"

# # ---------- HEADERS ----------
# HEADERS = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                   "AppleWebKit/537.36 (KHTML, like Gecko) "
#                   "Chrome/118.0.0.0 Safari/537.36",
#     "Referer": LOGIN_URL,
#     "Accept-Language": "en-US,en;q=0.9",
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
# }

# # ---------- SESSION & LOGIN ----------
# session = requests.Session()

# # Step 1: Get login page (to fetch cookies + hidden inputs)
# resp = session.get(LOGIN_URL, headers=HEADERS)
# soup = BeautifulSoup(resp.text, "html.parser")

# # Extract hidden inputs (like _wpnonce)
# form_data = {tag["name"]: tag.get("value", "")
#              for tag in soup.find_all("input", {"type": "hidden"})
#              if tag.has_attr("name")}

# # Add login fields (update field names if needed)
# form_data.update({
#     "username": USERNAME,  # if login fails, try "log"
#     "password": PASSWORD,  # if login fails, try "pwd"
#     "rememberme": "forever",
#     "login": "Log in"      # if login fails, try "wp-submit"
# })

# # Step 2: Post login
# resp = session.post(LOGIN_URL, data=form_data, headers=HEADERS, allow_redirects=True)

# if "logout" in resp.text.lower() or "my-account" in resp.url:
#     print("✅ Login successful!")
# else:
#     print("❌ Login failed. Check field names or credentials.")
#     exit()

# # ---------- SCRAPE VIP PAGES ----------
# all_products = []

# for page_num in range(START_PAGE, END_PAGE + 1):
#     url = VIP_PAGE_TEMPLATE.format(page_num=page_num)
#     print(f"Scraping {url}")
#     resp = session.get(url, headers=HEADERS)
    
#     # Check if we were redirected to login (not authorized)
#     if resp.status_code != 200 or "my-account" in resp.url:
#         print(f"⚠️ Failed to load {url} or redirected to login. Skipping.")
#         continue

#     soup = BeautifulSoup(resp.text, "html.parser")

#     # --- Wrapper based on your XPath converted to CSS selector ---
#     wrapper = soup.select_one("main > section:nth-of-type(3) > div > div > div > div > div > div:nth-of-type(1)")
#     if not wrapper:
#         print(f"No wrapper found on page {page_num}")
#         continue

#     # Assuming each product is a direct child div inside the wrapper
#     cards = wrapper.find_all("div", recursive=False)

#     for card in cards:
#         title = card.find("h2").get_text(strip=True) if card.find("h2") else ""
#         desc = card.find("p").get_text(strip=True) if card.find("p") else ""
#         img = card.find("img")["src"] if card.find("img") else ""
#         author = card.find("a", class_="author")["href"] if card.find("a", class_="author") else ""
#         version = ""
#         text_blob = card.get_text(" ", strip=True)
#         m = re.search(r"Version\s*([0-9]+(?:\.[0-9a-zA-Z\-_\.]+)*)", text_blob, re.I)
#         if m:
#             version = m.group(1)

#         product = {
#             "title": title,
#             "description": desc,
#             "image": img,
#             "author": author,
#             "version": version,
#             "page_url": url
#         }
#         all_products.append(product)

#     # Polite delay to avoid hammering the server
#     time.sleep(1)

# # ---------- SAVE ----------
# df = pd.DataFrame(all_products)
# df.to_csv(CSV_OUT, index=False, encoding="utf-8-sig")
# print(f"✅ Saved {len(df)} products to {CSV_OUT}")


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
from tqdm import tqdm
import pandas as pd
import time

# ---------- CONFIG ----------
USERNAME = "pgupta"
PASSWORD = "MFb25sHhc2jE"
LOGIN_URL = "https://gpldesigner.com/my-account/"
VIP_PAGE_TEMPLATE = "https://gpldesigner.com/vip-download-area/page/{page_num}/"
START_PAGE = 1
END_PAGE = 63
CSV_OUT = "scraped_products.csv"

# ---------- SELENIUM SETUP ----------
options = Options()
options.add_argument("--headless=new")  # fully headless
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-gpu")
options.add_argument("--disable-extensions")
options.add_argument("--log-level=3")

driver = webdriver.Chrome(options=options)

# ---------- LOGIN ----------
driver.get(LOGIN_URL)
time.sleep(2)

driver.find_element(By.ID, "username").send_keys(USERNAME)
driver.find_element(By.ID, "password").send_keys(PASSWORD)
driver.find_element(By.CSS_SELECTOR, "p:nth-of-type(3) > button").click()
time.sleep(3)

if "my-account" in driver.current_url.lower():
    print("✅ Login successful!")
else:
    print("❌ Login failed. Check credentials or page structure.")
    driver.quit()
    exit()

# ---------- SCRAPE VIP PAGES ----------
all_products = []

for page_num in tqdm(range(START_PAGE, END_PAGE + 1), desc="Scraping pages"):
    url = VIP_PAGE_TEMPLATE.format(page_num=page_num)
    driver.get(url)
    time.sleep(3)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # Select only the first wrapper (exact wrapper for products)
    product_wrapper = soup.select_one(
        "body > div:nth-of-type(1) > main > section:nth-of-type(3) > div > div > div > div > div > div:nth-of-type(1)"
    )

    if not product_wrapper:
        continue

    # Get all article products inside the first wrapper
    articles = product_wrapper.find_all("article", class_="w-grid-item")

    # Filter only real products (ignore memberships / other blocks)
    articles = [a for a in articles if "type-product" in a.get("class", [])]

    for art in articles:
        h1 = art.find("h1", class_="woocommerce-loop-product__title")
        title = h1.get_text(strip=True) if h1 else ""

        category_link = art.find("a", href=lambda x: x and "/cat/" in x)
        category = category_link.get_text(strip=True) if category_link else ""

        brand_link = art.find("a", href=lambda x: x and "/brands/" in x)
        brand = brand_link.get_text(strip=True) if brand_link else ""

        img = art.find("img")
        image_url = img["src"] if img else ""

        link_tag = art.find("a", href=True)
        product_url = link_tag["href"] if link_tag else ""

        all_products.append({
            "title": title,
            "category": category,
            "brand": brand,
            "image": image_url,
            "url": product_url
        })

# ---------- SAVE TO CSV ----------
driver.quit()
df = pd.DataFrame(all_products)
df.to_csv(CSV_OUT, index=False, encoding="utf-8-sig")
print(f"✅ Saved {len(df)} products to {CSV_OUT}")
