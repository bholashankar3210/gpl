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
INPUT_CSV = "final_pro.csv"        # CSV with URL column
OUTPUT_CSV = "final_pro_detailed.csv"
URL_COLUMN = "url"                 # Column in CSV containing product URLs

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

# ---------- READ FINAL_PRO CSV ----------
df_urls = pd.read_csv(INPUT_CSV)
if URL_COLUMN not in df_urls.columns:
    raise ValueError(f"Column '{URL_COLUMN}' not found in {INPUT_CSV}")

all_products = []

# ---------- SCRAPE EACH PRODUCT PAGE ----------
for url in tqdm(df_urls[URL_COLUMN], desc="Scraping product pages"):
    driver.get(url)
    time.sleep(3)  # wait for page to load fully

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # ---------- SCRAPE REQUIRED FIELDS ----------
    # Name / Title
    name_tag = soup.find("h1", class_="product_title")
    name = name_tag.get_text(strip=True) if name_tag else ""

    # Description
    desc_tag = soup.find("div", class_="woocommerce-product-details__short-description")
    description = desc_tag.get_text(" ", strip=True) if desc_tag else ""

    # Sale Price
    sale_tag = soup.find("p", class_="price")
    sale_price = ""
    regular_price = ""
    if sale_tag:
        ins = sale_tag.find("ins")
        del_tag = sale_tag.find("del")
        if ins:
            sale_price = ins.get_text(strip=True)
        if del_tag:
            regular_price = del_tag.get_text(strip=True)
        if not ins and not del_tag:
            sale_price = sale_tag.get_text(strip=True)

    # Categories
    categories = []
    cats = soup.find_all("a", href=lambda x: x and "/cat/" in x)
    for c in cats:
        categories.append(c.get_text(strip=True))
    categories_str = ", ".join(categories)

    # Images
    images = []
    img_tags = soup.find_all("img", class_="wp-post-image")
    for img in img_tags:
        images.append(img.get("src"))
    images_str = ", ".join(images)

    # Download link(s)
    download_tags = soup.find_all("a", class_="yith-wcmbs-download-button")
    download_urls = []
    for d in download_tags:
        download_urls.append(d.get("href"))
    download_urls_str = ", ".join(download_urls)

    # Append row
    all_products.append({
        "Name": name,
        "Description": description,
        "Sale price": sale_price,
        "Regular price": regular_price,
        "Categories": categories_str,
        "Images": images_str,
        "Download URLs": download_urls_str,
        # You can add other columns here, leave empty if not available
        "Download limit": "",
        "Download expiry days": "",
        "Parent": "",
        "Grouped products": "",
        "Upsells": "",
        "Cross-sells": "",
        "External URL": "",
        "Button text": "",
        "Position": "",
        "Brands": "",
        "Rey Swatches": "",
        "Rey Variations extra images": "",
        "Download 1 ID": "",
        "Download 1 name": "",
        "Download 1 URL": ""
    })

# ---------- SAVE TO CSV ----------
driver.quit()
df_final = pd.DataFrame(all_products)
df_final.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
print(f"✅ Saved {len(df_final)} products to {OUTPUT_CSV}")
