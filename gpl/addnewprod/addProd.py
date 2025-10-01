# import os
# import time
# import pandas as pd
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from bs4 import BeautifulSoup
# import requests
# from tqdm import tqdm
# from datetime import datetime

# # ---------- CONFIG ----------
# USERNAME = "pgupta"
# PASSWORD = "MFb25sHhc2jE"
# LOGIN_URL = "https://gpldesigner.com/my-account/"
# INPUT_FILE = "unique_scraped_products.csv"
# OUTPUT_FILE = "final_import.csv"
# DOWNLOAD_DIR = "downloads"

# os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# # ---------- SELENIUM SETUP ----------
# options = Options()
# options.add_argument("--headless=new")
# options.add_argument("--window-size=1920,1080")
# options.add_argument("--disable-gpu")
# options.add_argument("--disable-extensions")
# driver = webdriver.Chrome(options=options)

# # ---------- LOGIN ----------
# driver.get(LOGIN_URL)
# time.sleep(10)
# driver.find_element(By.ID, "username").send_keys(USERNAME)
# driver.find_element(By.ID, "password").send_keys(PASSWORD)
# driver.find_element(By.CSS_SELECTOR, "p:nth-of-type(3) > button").click()
# time.sleep(3)

# if "my-account" in driver.current_url.lower():
#     print("✅ Login successful!")
# else:
#     print("❌ Login failed.")
#     driver.quit()
#     exit()

# # ---------- LOAD INPUT ----------
# df = pd.read_csv(INPUT_FILE)
# all_data = []

# # ---------- SCRAPE LOOP ----------
# for url in tqdm(df["url"], desc="Scraping product pages"):
#     driver.get(url)
#     time.sleep(3)

#     soup = BeautifulSoup(driver.page_source, "html.parser")

#     # --- Extract values via XPath or CSS ---
#     try:
#         name = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[1]/div/div/h1").text.strip()
#     except:
#         name = ""

#     try:
#         desc = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[3]/div[2]/div/div/div/div[1]/div[1]/div/div/section[1]/div/div").text.strip()
#     except:
#         desc = ""

#     try:
#         sale_price = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/p/ins/span").text.strip()
#     except:
#         sale_price = ""

#     try:
#         reg_price = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/p/del/span").text.strip()
#     except:
#         reg_price = ""

#     try:
#         category = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[2]/div/a").text.strip()
#     except:
#         category = ""

#     try:
#         version = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[1]").text.strip()
#     except:
#         version = ""

#     try:
#         author_link_elem = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[3]/div[2]/span[2]/a")
#         author_link = author_link_elem.get_attribute("href")
#     except:
#         author_link = ""

#     try:
#         image_url = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[1]/div/div/img").get_attribute("src")
#     except:
#         image_url = ""

#     try:
#         download_url = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[6]/div[1]/div/a").get_attribute("href")
#     except:
#         download_url = ""

#     # --- Download files ---
#     title_slug = name.replace(" ", "-").replace("/", "-").lower()
#     now = datetime.now()
#     year, month = now.year, str(now.month).zfill(2)

#     # image file
#     if image_url:
#         img_path = os.path.join(DOWNLOAD_DIR, f"{title_slug}.jpg")
#         try:
#             r = requests.get(image_url, timeout=10)
#             with open(img_path, "wb") as f:
#                 f.write(r.content)
#         except:
#             pass

#     # zip file
#     if download_url:
#         zip_path = os.path.join(DOWNLOAD_DIR, f"{title_slug}.zip")
#         try:
#             r = requests.get(download_url, timeout=20)
#             with open(zip_path, "wb") as f:
#                 f.write(r.content)
#         except:
#             pass

#     # Construct "Download 1 name" and "Download 1 URL"
#     download1_name = f"{title_slug}.zip"
#     download1_url = f"https://gplmonk.com/wp-content/uploads/woocommerce_uploads/{year}/{month}/{title_slug}.zip"

#     # --- Build product dict ---
#     product = {
#         "ID": "",
#         "Type": "simple, downloadable",
#         "SKU": "",
#         "GTIN,UPC,EAN,or ISBN": "",
#         "Name": name,
#         "Published": 1,
#         "Is featured?": 0,
#         "Visibility in catalog": "visible",
#         "Short description": "",
#         "Description": desc,
#         "Date sale price starts": "",
#         "Date sale price ends": "",
#         "Tax status": "taxable",
#         "Tax class": "",
#         "In stock?": 1,
#         "Stock": "",
#         "Low stock amount": "",
#         "Backorders allowed?": 0,
#         "Sold individually?": 0,
#         "Weight (kg)": "",
#         "Length (cm)": "",
#         "Width (cm)": "",
#         "Height (cm)": "",
#         "Allow customer reviews?": 0,
#         "Purchase note": "",
#         "Sale price": sale_price,
#         "Regular price": reg_price,
#         "Categories": category,
#         "Tags": "",
#         "Shipping class": "",
#         "Images": f"https://gplmonk.com/wp-content/uploads/{year}/{month}/{title_slug}.jpg",
#         "Download limit": -1,
#         "Download expiry days": -1,
#         "Parent": "",
#         "Grouped products": "",
#         "Upsells": "",
#         "Cross-sells": "",
#         "External URL": "",
#         "Button text": "",
#         "Position": 0,
#         "Brands": "",
#         "Rey Swatches": "",
#         "Rey Variations extra images": "",
#         "Download 1 ID": "",
#         "Download 1 name": download1_name,
#         "Download 1 URL": download1_url,
#         "Meta: version": version,
#         "Meta: author_link": author_link
#     }

#     all_data.append(product)

# # ---------- SAVE ----------
# driver.quit()
# out_df = pd.DataFrame(all_data)
# out_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
# print(f"✅ Saved {len(out_df)} products to {OUTPUT_FILE}")




########FILE IS DOWNLOAIDNG IN BELOW CODE ####

# import requests
# import pandas as pd
# from tqdm import tqdm
# from urllib.parse import urlparse
# import os
# from lxml import html

# # --- CONFIGURATION ---
# CSV_FILE = 'unique_scraped_products.csv'           # Replace with your actual CSV file name
# URL_COLUMN_NAME = 'url'         # Replace if your column is named differently (e.g., 'product_url')
# LOGIN_URL = 'https://gpldesigner.com/my-account/'
# DOWNLOAD_FOLDER = 'downloads' 

# # !! REPLACE WITH YOUR ACTUAL CREDENTIALS !!
# USERNAME = 'pgupta'
# PASSWORD = 'MFb25sHhc2jE'

# # The highly specific XPath for the download link on the product page
# # NOTE: This XPath is extremely brittle. If it fails, you must inspect the page 
# # to find a more robust identifier (like an ID or a class).
# DOWNLOAD_LINK_XPATH = '/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[6]/div[1]/div/a'

# # Headers to prevent 403 Forbidden errors by mimicking a real browser
# HEADERS = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
#     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
#     'Accept-Language': 'en-US,en;q=0.5',
#     'Connection': 'keep-alive',
# }
# # ---------------------

# def login_and_get_session(username, password, login_url):
#     """Logs in, handles nonces, and returns an authenticated requests Session object."""
#     print("Attempting to log in...")
    
#     session = requests.Session()
    
#     # 1. GET the login page with a real browser User-Agent
#     try:
#         r = session.get(login_url, headers=HEADERS) 
#         r.raise_for_status() 
#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching login page (Check for 403 Forbidden): {e}")
#         return None

#     # 2. Extract the Nonce and other hidden fields needed for WooCommerce/WordPress login
#     tree = html.fromstring(r.content)
#     # Common WooCommerce/WordPress nonce field name
#     nonce_value = tree.xpath('//input[@name="woocommerce-login-nonce"]/@value')
#     # Common WooCommerce/WordPress redirect field
#     redirect_value = tree.xpath('//input[@name="_wp_http_referer"]/@value')

#     login_payload = {
#         'username': username,
#         'password': password,
#         'login': 'Log in',  # Common submit button name
#     }

#     # Add nonce and referrer if found
#     if nonce_value:
#         login_payload['woocommerce-login-nonce'] = nonce_value[0]
#         print(f"Nonce found: {nonce_value[0][:10]}...")
#     else:
#         print("Warning: WooCommerce Nonce not found. Login may fail.")
        
#     if redirect_value:
#         login_payload['_wp_http_referer'] = redirect_value[0]
    
#     # 3. POST the login data with the session cookies and headers
#     try:
#         p = session.post(login_url, data=login_payload, headers=HEADERS, allow_redirects=True)
#         p.raise_for_status()
#     except requests.exceptions.RequestException as e:
#         print(f"Error during login POST: {e}")
#         return None

#     # Check for a successful login by looking for a 'logout' link or presence of the account dashboard
#     if 'my-account' in p.url and ('customer-logout' in p.text or 'Dashboard' in p.text):
#         print("Login successful! Session established.")
#         return session
#     else:
#         print("Login failed. Check username/password and form field names/structure.")
#         return None

# def download_file(session, product_url, download_folder):
#     """Visits the product URL, finds the download link, and downloads the file."""
#     print(f"\nProcessing URL: {product_url}")
    
#     # 1. Visit the product page to get the download link
#     try:
#         r = session.get(product_url, headers=HEADERS)
#         r.raise_for_status()
#     except requests.exceptions.RequestException as e:
#         print(f"Error visiting product page: {e}")
#         return

#     # 2. Parse the HTML to find the download URL using the XPath
#     tree = html.fromstring(r.content)
#     download_link_elements = tree.xpath(DOWNLOAD_LINK_XPATH)
    
#     if not download_link_elements:
#         print(f"ERROR: Could not find download link using XPath on {product_url}")
#         return
        
#     download_href = download_link_elements[0].get('href')
    
#     if not download_href:
#         print(f"ERROR: Download link element found, but 'href' attribute is missing on {product_url}")
#         return
        
#     # Attempt to resolve the download URL (handles relative paths or redirects)
#     # We make a HEAD request (or non-redirecting GET) to get the final location
#     try:
#         head_response = session.head(download_href, allow_redirects=True, headers=HEADERS)
#         head_response.raise_for_status()
#         download_url = head_response.url
#     except requests.exceptions.RequestException as e:
#         print(f"Error resolving download link {download_href}: {e}. Using original href as fallback.")
#         download_url = download_href
        
#     print(f"Resolved download URL: {download_url}")
    
#     # 3. Perform the actual file download using the authenticated session
#     try:
#         response = session.get(download_url, stream=True, headers=HEADERS)
#         response.raise_for_status()
#     except requests.exceptions.RequestException as e:
#         print(f"Error downloading file from {download_url}: {e}")
#         return

#     # 4. Determine the filename
#     content_disposition = response.headers.get('Content-Disposition')
#     if content_disposition and 'filename=' in content_disposition:
#         # Extract filename from Content-Disposition header
#         filename = content_disposition.split('filename=')[1].strip('"')
#     else:
#         # Fallback to using the URL path and appending a generic name if needed
#         path = urlparse(download_url).path
#         filename = os.path.basename(path)
#         if not filename or not filename.endswith(('.zip', '.rar', '.7z')):
#             # Create a more robust filename using the product URL as a base
#             product_name = os.path.basename(urlparse(product_url).path.strip('/'))
#             filename = f"{product_name}_download.zip"
            
#     filepath = os.path.join(download_folder, filename)
    
#     # Get total file size from header for the progress bar
#     total_size = int(response.headers.get('content-length', 0))
#     chunk_size = 8192 # 8KB chunk size
    
#     # 5. Write the file with the progress bar
#     print(f"Saving to: {filepath}")
    
#     with open(filepath, 'wb') as f:
#         with tqdm(
#             total=total_size, 
#             unit='B', 
#             unit_scale=True, 
#             unit_divisor=1024, 
#             desc=f"Downloading {filename}", 
#             miniters=1
#         ) as bar:
#             for chunk in response.iter_content(chunk_size=chunk_size):
#                 if chunk: 
#                     f.write(chunk)
#                     bar.update(len(chunk))

#     print(f"Successfully downloaded: {filename} 🎉")

# def main():
#     # 1. Ensure the download directory exists
#     os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

#     # 2. Read the URLs from the CSV file
#     try:
#         df = pd.read_csv(CSV_FILE)
#         if URL_COLUMN_NAME not in df.columns:
#             print(f"Error: CSV file must contain a column named '{URL_COLUMN_NAME}'")
#             return
#         urls = df[URL_COLUMN_NAME].tolist()
#     except FileNotFoundError:
#         print(f"Error: CSV file not found at {CSV_FILE}")
#         return
#     except Exception as e:
#         print(f"Error reading CSV file: {e}")
#         return

#     # 3. Establish the authenticated session
#     session = login_and_get_session(USERNAME, PASSWORD, LOGIN_URL)
    
#     if not session:
#         print("\nAborting: Could not establish a valid login session.")
#         return

#     # 4. Process each URL
#     for url in urls:
#         download_file(session, url, DOWNLOAD_FOLDER)
        
#     print("\n--- All downloads complete. ---")

# if __name__ == "__main__":
#     main()


####PERFECT RUNNING FILE###

# import os
# import time
# import pandas as pd
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from bs4 import BeautifulSoup
# import requests
# from tqdm import tqdm
# from datetime import datetime
# from urllib.parse import urlparse # Added for better filename extraction

# # ---------- CONFIG ----------
# USERNAME = "pgupta"
# PASSWORD = "MFb25sHhc2jE"
# LOGIN_URL = "https://gpldesigner.com/my-account/"
# INPUT_FILE = "unique_scraped_products.csv"
# OUTPUT_FILE = "final_import.csv"
# DOWNLOAD_DIR = "downloads"

# os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# # Headers to mimic a real browser for the requests library (for image download)
# HEADERS = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
#     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
#     'Accept-Language': 'en-US,en;q=0.5',
#     'Connection': 'keep-alive',
# }

# # ---------- SELENIUM SETUP ----------
# options = Options()
# options.add_argument("--headless=new")
# options.add_argument("--window-size=1920,1080")
# options.add_argument("--disable-gpu")
# options.add_argument("--disable-extensions")
# # IMPORTANT: Use the same User-Agent as the requests HEADEARS to maintain consistency
# options.add_argument(f"user-agent={HEADERS['User-Agent']}")
# driver = webdriver.Chrome(options=options)

# # ---------- LOGIN ----------
# print("Starting login process...")
# driver.get(LOGIN_URL)
# # Wait for the page to fully load
# time.sleep(5) 

# # Attempt to find login elements by their standard IDs/names first for robustness
# try:
#     driver.find_element(By.NAME, "username").send_keys(USERNAME)
#     driver.find_element(By.NAME, "password").send_keys(PASSWORD)
#     # Finding the login button by its name or class is usually more robust than a generic CSS selector
#     driver.find_element(By.NAME, "login").click() 
# except Exception as e:
#     print(f"Error finding login elements. Check website structure. Error: {e}")
#     driver.quit()
#     exit()

# time.sleep(5) # Wait for login redirect

# if "my-account" in driver.current_url.lower():
#     print("✅ Login successful!")
# else:
#     # Check for error messages to provide better feedback
#     try:
#         error_message = driver.find_element(By.CLASS_NAME, 'woocommerce-error').text
#         print(f"❌ Login failed. Error message: {error_message}")
#     except:
#         print("❌ Login failed. Current URL is not my-account and no error message found.")
#     driver.quit()
#     exit()

# # **NEW: Create an authenticated requests session from the Selenium driver cookies**
# # This session will be used for authenticated ZIP download
# session = requests.Session()
# for cookie in driver.get_cookies():
#     session.cookies.set(cookie['name'], cookie['value'])
# session.headers.update(HEADERS) # Add User-Agent and other headers to the session

# # ---------- LOAD INPUT ----------
# df = pd.read_csv(INPUT_FILE)
# all_data = []

# # ---------- SCRAPE LOOP ----------
# for url in tqdm(df["url"], desc="Scraping & Downloading"):
#     driver.get(url)
#     time.sleep(3) # Wait for page content to load

#     soup = BeautifulSoup(driver.page_source, "html.parser")

#     # --- Extract values via XPath ---
#     # NOTE: I am keeping your original XPATHs as they seem to work for you
#     try:
#         name = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[1]/div/div/h1").text.strip()
#     except:
#         name = ""

#     try:
#         desc = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[3]/div[2]/div/div/div/div[1]/div[1]/div/div/section[1]/div/div").text.strip()
#     except:
#         desc = ""

#     try:
#         # Adjusted XPATH for sale_price to be more flexible, but kept your original structure
#         sale_price = driver.find_element(By.XPATH, "//p[contains(@class, 'price')]//ins/span[contains(@class, 'amount')]").text.strip()
#     except:
#         sale_price = ""

#     try:
#         # Adjusted XPATH for reg_price to be more flexible, but kept your original structure
#         reg_price = driver.find_element(By.XPATH, "//p[contains(@class, 'price')]//del/span[contains(@class, 'amount')]").text.strip()
#     except:
#         reg_price = ""

#     try:
#         category = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[2]/div/a").text.strip()
#     except:
#         category = ""

#     try:
#         # Added a check for 'version' or similar text
#         version_text = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[1]").text.strip()
#         # You may need to clean this up, e.g., if it says "Version: 5.0", you might only want "5.0"
#         version = version_text.split(':')[-1].strip() if ':' in version_text else version_text
#     except:
#         version = ""

#     try:
#         author_link_elem = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[3]/div[2]/span[2]/a")
#         author_link = author_link_elem.get_attribute("href")
#     except:
#         author_link = ""

#     try:
#         image_url = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[1]/div/div/img").get_attribute("src")
#     except:
#         image_url = ""

#     try:
#         download_url = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[6]/div[1]/div/a").get_attribute("href")
#     except:
#         download_url = ""

#     # --- Prepare file names ---
#     title_slug = name.replace(" ", "-").replace("/", "-").replace("\\", "-").lower() or urlparse(url).path.strip('/').replace('/', '-')
#     now = datetime.now()
#     year, month = now.year, str(now.month).zfill(2)

#     # --- Download files (Image) ---
#     img_path = ""
#     if image_url and title_slug:
#         img_path = os.path.join(DOWNLOAD_DIR, f"{title_slug}.jpg")
#         try:
#             # Use a standard requests object for the public image URL
#             r = requests.get(image_url, timeout=10, headers=HEADERS)
#             r.raise_for_status()
#             with open(img_path, "wb") as f:
#                 f.write(r.content)
#         except Exception as e:
#             # print(f"Warning: Failed to download image from {image_url}. Error: {e}")
#             pass

#     # --- Download files (ZIP) ---
#     zip_path = ""
#     if download_url and title_slug:
#         zip_path = os.path.join(DOWNLOAD_DIR, f"{title_slug}.zip")
#         try:
#             # **CRITICAL CHANGE: Use the authenticated 'session' object**
#             # ** and stream for progress bar **
#             response = session.get(download_url, stream=True, timeout=30)
#             response.raise_for_status() # Check for errors (e.g., 404, 403)

#             total_size = int(response.headers.get('content-length', 0))
#             chunk_size = 8192

#             # Use tqdm for the progress bar
#             with open(zip_path, 'wb') as f:
#                 with tqdm(
#                     total=total_size, 
#                     unit='B', 
#                     unit_scale=True, 
#                     unit_divisor=1024, 
#                     desc=f"ZIP: {title_slug[:30]}", 
#                     miniters=1,
#                     leave=False # Ensure the ZIP progress bar disappears after completion
#                 ) as bar:
#                     for chunk in response.iter_content(chunk_size=chunk_size):
#                         if chunk: 
#                             f.write(chunk)
#                             bar.update(len(chunk))
            
#         except Exception as e:
#             # print(f"Warning: Failed to download ZIP from {download_url}. Error: {e}")
#             pass
    
#     # Construct "Download 1 name" and "Download 1 URL"
#     download1_name = f"{title_slug}.zip"
#     # IMPORTANT: The URL should point to YOUR server where you host the file
#     download1_url = f"https://gplmonk.com/wp-content/uploads/woocommerce_uploads/{year}/{month}/{title_slug}.zip"

#     # --- Build product dict ---
#     product = {
#         "ID": "",
#         "Type": "simple, downloadable",
#         "SKU": "",
#         "GTIN,UPC,EAN,or ISBN": "",
#         "Name": name,
#         "Published": 1,
#         "Is featured?": 0,
#         "Visibility in catalog": "visible",
#         "Short description": "",
#         "Description": desc,
#         "Date sale price starts": "",
#         "Date sale price ends": "",
#         "Tax status": "taxable",
#         "Tax class": "",
#         "In stock?": 1,
#         "Stock": "",
#         "Low stock amount": "",
#         "Backorders allowed?": 0,
#         "Sold individually?": 0,
#         "Weight (kg)": "",
#         "Length (cm)": "",
#         "Width (cm)": "",
#         "Height (cm)": "",
#         "Allow customer reviews?": 0,
#         "Purchase note": "",
#         "Sale price": sale_price,
#         "Regular price": reg_price,
#         "Categories": category,
#         "Tags": "",
#         "Shipping class": "",
#         "Images": f"https://gplmonk.com/wp-content/uploads/woocommerce_uploads/{year}/{month}/{title_slug}.jpg",
#         "Download limit": -1,
#         "Download expiry days": -1,
#         "Parent": "",
#         "Grouped products": "",
#         "Upsells": "",
#         "Cross-sells": "",
#         "External URL": "",
#         "Button text": "",
#         "Position": 0,
#         "Brands": "",
#         "Rey Swatches": "",
#         "Rey Variations extra images": "",
#         "Download 1 ID": "",
#         "Download 1 name": download1_name,
#         "Download 1 URL": download1_url,
#         "Meta: version": version,
#         "Meta: author_link": author_link
#     }

#     all_data.append(product)

# # ---------- SAVE ----------
# driver.quit()
# out_df = pd.DataFrame(all_data)
# out_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
# print(f"\n✅ Saved {len(out_df)} products to {OUTPUT_FILE}")





import os
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import requests
from tqdm import tqdm
from datetime import datetime
from urllib.parse import urlparse # Added for better filename extraction

# ---------- CONFIG ----------
USERNAME = "pgupta"
PASSWORD = "MFb25sHhc2jE"
LOGIN_URL = "https://gpldesigner.com/my-account/"
INPUT_FILE = "unique_scraped_products.csv"
OUTPUT_FILE = "final_import.csv"
DOWNLOAD_DIR = "downloads"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Headers to mimic a real browser for the requests library (for image download)
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
}


# --- Utility Function to Map MIME Type to Extension ---
def get_extension_from_mime(mime_type):
    """Maps a standard MIME type to a file extension."""
    mime_type = mime_type.lower()
    if 'image/jpeg' in mime_type or 'image/pjpeg' in mime_type:
        return ".jpg"
    elif 'image/png' in mime_type:
        return ".png"
    elif 'image/gif' in mime_type:
        return ".gif"
    elif 'image/webp' in mime_type:
        return ".webp"
    # Fallback to .jpg if type is unknown or missing
    return ".jpg"



# ---------- SELENIUM SETUP ----------
options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-gpu")
options.add_argument("--disable-extensions")
# IMPORTANT: Use the same User-Agent as the requests HEADEARS to maintain consistency
options.add_argument(f"user-agent={HEADERS['User-Agent']}")
driver = webdriver.Chrome(options=options)

# ---------- LOGIN ----------
print("Starting login process...")
driver.get(LOGIN_URL)
# Wait for the page to fully load
time.sleep(5) 

# Attempt to find login elements by their standard IDs/names first for robustness
try:
    driver.find_element(By.NAME, "username").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    # Finding the login button by its name or class is usually more robust than a generic CSS selector
    driver.find_element(By.NAME, "login").click() 
except Exception as e:
    print(f"Error finding login elements. Check website structure. Error: {e}")
    driver.quit()
    exit()

time.sleep(5) # Wait for login redirect

if "my-account" in driver.current_url.lower():
    print("✅ Login successful!")
else:
    # Check for error messages to provide better feedback
    try:
        error_message = driver.find_element(By.CLASS_NAME, 'woocommerce-error').text
        print(f"❌ Login failed. Error message: {error_message}")
    except:
        print("❌ Login failed. Current URL is not my-account and no error message found.")
    driver.quit()
    exit()

# **NEW: Create an authenticated requests session from the Selenium driver cookies**
# This session will be used for authenticated ZIP download
session = requests.Session()
for cookie in driver.get_cookies():
    session.cookies.set(cookie['name'], cookie['value'])
session.headers.update(HEADERS) # Add User-Agent and other headers to the session

# ---------- LOAD INPUT ----------
df = pd.read_csv(INPUT_FILE)
all_data = []

# ---------- SCRAPE LOOP ----------
for url in tqdm(df["url"], desc="Scraping & Downloading"):
    driver.get(url)
    time.sleep(3) # Wait for page content to load

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # --- Extract values via XPath ---
    # NOTE: I am keeping your original XPATHs as they seem to work for you
    try:
        name = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[1]/div/div/h1").text.strip()
    except:
        name = ""

    try:
        desc = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[3]/div[2]/div/div/div/div[1]/div[1]/div/div/section[1]/div/div").text.strip()
    except:
        desc = ""

    try:
        # Adjusted XPATH for sale_price to be more flexible, but kept your original structure
        sale_price = driver.find_element(By.XPATH, "//p[contains(@class, 'price')]//ins/span[contains(@class, 'amount')]").text.strip()
    except:
        sale_price = ""

    try:
        # Adjusted XPATH for reg_price to be more flexible, but kept your original structure
        reg_price = driver.find_element(By.XPATH, "//p[contains(@class, 'price')]//del/span[contains(@class, 'amount')]").text.strip()
    except:
        reg_price = ""

    try:
        category = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[2]/div/a").text.strip()
    except:
        category = ""

    try:
        # Added a check for 'version' or similar text
        version_text = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[1]").text.strip()
        # You may need to clean this up, e.g., if it says "Version: 5.0", you might only want "5.0"
        version = version_text.split(':')[-1].strip() if ':' in version_text else version_text
    except:
        version = ""

    try:
        author_link_elem = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[3]/div[2]/span[2]/a")
        author_link = author_link_elem.get_attribute("href")
    except:
        author_link = ""

    try:
        image_url = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[1]/div/div/img").get_attribute("src")
    except:
        image_url = ""

    try:
        download_url = driver.find_element(By.XPATH, "/html/body/div[1]/main/section[2]/div/div/div/div/div[2]/div[2]/div/div[3]/div[6]/div[1]/div/a").get_attribute("href")
    except:
        download_url = ""

    # --- Prepare file names ---
    title_slug = name.replace(" ", "-").replace("/", "-").replace("\\", "-").lower() or urlparse(url).path.strip('/').replace('/', '-')
    now = datetime.now()
    year, month = now.year, str(now.month).zfill(2)

    # --- Download files (Image) ---
    
# ... (code before image download) ...

    # --- Prepare file names ---
    title_slug = name.replace(" ", "-").replace("/", "-").replace("\\", "-").lower() or urlparse(url).path.strip('/').replace('/', '-')
    if not title_slug:
        title_slug = urlsplit(url).path.strip('/').replace('/', '-')
        
    now = datetime.now()
    year, month = now.year, str(now.month).zfill(2)

    # --- Download files (Image) - DYNAMIC EXTENSION ---
    img_path = ""
    image_extension = "" # 💡 CRITICAL: Initialize dynamic extension variable
    
    if image_url and title_slug:
        try:
            # Use requests.get() to download the file and read headers
            r = requests.get(image_url, timeout=10, headers=HEADERS, stream=True)
            r.raise_for_status()
            
            # Determine the extension from the Content-Type header
            content_type = r.headers.get('Content-Type', '').lower()
            image_extension = get_extension_from_mime(content_type) # 💡 Get the true extension

            # Construct the path with the dynamic extension
            img_path = os.path.join(DOWNLOAD_DIR, f"{title_slug}{image_extension}")
            
            # Write the content to the file
            with open(img_path, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk: 
                        f.write(chunk)

        except Exception as e:
            # print(f"Warning: Failed to download image from {image_url}. Error: {e}")
            image_extension = ".jpg" # Fallback if download fails
            pass
    
    # Ensure extension is set, even if the image wasn't available
    if not image_extension:
        image_extension = ".jpg" 
   

    # --- Download files (ZIP) ---
    zip_path = ""
    if download_url and title_slug:
        zip_path = os.path.join(DOWNLOAD_DIR, f"{title_slug}.zip")
        try:
            # **CRITICAL CHANGE: Use the authenticated 'session' object**
            # ** and stream for progress bar **
            response = session.get(download_url, stream=True, timeout=30)
            response.raise_for_status() # Check for errors (e.g., 404, 403)

            total_size = int(response.headers.get('content-length', 0))
            chunk_size = 8192

            # Use tqdm for the progress bar
            with open(zip_path, 'wb') as f:
                with tqdm(
                    total=total_size, 
                    unit='B', 
                    unit_scale=True, 
                    unit_divisor=1024, 
                    desc=f"ZIP: {title_slug[:30]}", 
                    miniters=1,
                    leave=False # Ensure the ZIP progress bar disappears after completion
                ) as bar:
                    for chunk in response.iter_content(chunk_size=chunk_size):
                        if chunk: 
                            f.write(chunk)
                            bar.update(len(chunk))
            
        except Exception as e:
            # print(f"Warning: Failed to download ZIP from {download_url}. Error: {e}")
            pass
    
    # Construct "Download 1 name" and "Download 1 URL"
    download1_name = f"{title_slug}.zip"
    # IMPORTANT: The URL should point to YOUR server where you host the file
    download1_url = f"https://gplmonk.com/wp-content/uploads/woocommerce_uploads/{year}/{month}/{title_slug}.zip"

    # --- Build product dict ---
    product = {
        "ID": "",
        "Type": "simple, downloadable",
        "SKU": "",
        "GTIN,UPC,EAN,or ISBN": "",
        "Name": name,
        "Published": 1,
        "Is featured?": 0,
        "Visibility in catalog": "visible",
        "Short description": "",
        "Description": desc,
        "Date sale price starts": "",
        "Date sale price ends": "",
        "Tax status": "taxable",
        "Tax class": "",
        "In stock?": 1,
        "Stock": "",
        "Low stock amount": "",
        "Backorders allowed?": 0,
        "Sold individually?": 0,
        "Weight (kg)": "",
        "Length (cm)": "",
        "Width (cm)": "",
        "Height (cm)": "",
        "Allow customer reviews?": 0,
        "Purchase note": "",
        "Sale price": sale_price,
        "Regular price": reg_price,
        "Categories": category,
        "Tags": "",
        "Shipping class": "",
        "Images": f"https://gplmonk.com/wp-content/uploads/woocommerce_uploads/{year}/{month}/{title_slug}{image_extension}",
        "Download limit": -1,
        "Download expiry days": -1,
        "Parent": "",
        "Grouped products": "",
        "Upsells": "",
        "Cross-sells": "",
        "External URL": "",
        "Button text": "",
        "Position": 0,
        "Brands": "",
        "Rey Swatches": "",
        "Rey Variations extra images": "",
        "Download 1 ID": "",
        "Download 1 name": download1_name,
        "Download 1 URL": download1_url,
        "Meta: version": version,
        "Meta: author_link": author_link
    }

    all_data.append(product)

# ---------- SAVE ----------
driver.quit()
out_df = pd.DataFrame(all_data)
out_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
print(f"\n✅ Saved {len(out_df)} products to {OUTPUT_FILE}")


