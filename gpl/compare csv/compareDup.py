import pandas as pd

# ---------- CONFIG ----------
SCRAPED_FILE = "scraped_productsAllpages.csv"
WC_FILE = "wc-product-export-30-9-2025-1759231993921.csv"
OUTPUT_FILE = "unique_scraped_products.csv"

# ---------- READ FILES ----------
scraped_df = pd.read_csv(SCRAPED_FILE)
wc_df = pd.read_csv(WC_FILE)

# normalize case & strip spaces
scraped_df["title_clean"] = scraped_df["title"].str.strip().str.lower()
wc_df["Name_clean"] = wc_df["Name"].str.strip().str.lower()

# filter only unique (not in WC export)
unique_df = scraped_df[~scraped_df["title_clean"].isin(wc_df["Name_clean"])].copy()

# drop helper column
unique_df = unique_df.drop(columns=["title_clean"], errors="ignore")

# ---------- SAVE ----------
unique_df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

print(f"✅ Unique products: {len(unique_df)}")
print(f"📂 Saved to {OUTPUT_FILE}")
