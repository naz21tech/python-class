from selenium import webdriver
from bs4 import BeautifulSoup
import time
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------
# ALLOWED BRANDS (UPDATED)
# --------------------------------------
ALLOWED_BRANDS = [
    "Samsung", "LG", "Hisense", "Sony", "TCL", "Skyworth",
    "Philips", "Sinotec", "Panasonic", "JVC", "Xiaomi",
    "Aiwa", "Telefunken", "Sansui", "Beko", "VisionPlus",
    "Acer", "Dell", "Proline"
]

# --------------------------------------
# SCRAPING FUNCTION
# --------------------------------------
def scrapping_Products(url):
    driver = webdriver.Chrome()
    driver.get(url)
    time.sleep(7)  # Allow time for page to load

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # Container for items
    product_items = soup.find_all("div", class_="search-product grid")

    products = []

    for item in product_items:
        name_tag = item.find("h4", class_="product-card-module_product-title_16xh8")
        price_tag = item.find("span", class_="currency plus currency-module_currency_29IIm")

        if name_tag and price_tag:
            name = name_tag.text.strip()
            price = price_tag.text.strip()

            # Extract brand (first word)
            brand = name.split()[0]

            # ✔️ Include ONLY brands from the allowed list
            if brand in ALLOWED_BRANDS:
                products.append({
                    "Product Name and specs": name,
                    "Price": price,
                    "Brand": brand
                })

    driver.quit()

    # Save to CSV
    df = pd.DataFrame(products)
    df.to_csv("tv.csv", index=False)
    print(df)


# --------------------------------------
# DATA CLEANING FUNCTION
# --------------------------------------
def clean_data():
    print("\nCleaning data...")

    df = pd.read_csv("tv.csv")

    # Convert price to integer
    df['clean_price'] = (
        df['Price']
        .str.replace("R", "", regex=False)
        .str.replace(",", "", regex=False)
        .astype(int)
    )

    df['brand'] = df['Brand']

    df['category'] = df['clean_price'].apply(
        lambda x: "Budget Friendly" if x < 4000 else
                  "Mid-Range" if x <= 8000 else
                  "Premium"
    )

    df.to_csv("tv_clean.csv", index=False)
    print("Cleaned data saved to tv_clean.csv")

    return df


# --------------------------------------
# ANALYSIS FUNCTION
# --------------------------------------
def analyze_data(df):
    print("\nStarting analysis...")

    # Price distribution
    plt.figure()
    plt.hist(df["clean_price"])
    plt.title("Price Distribution of TVs")
    plt.xlabel("Price (Rand)")
    plt.ylabel("Frequency")
    plt.savefig("tv_price_distribution.png")
    plt.close()

    # Brand count
    plt.figure()
    df["brand"].value_counts().plot(kind="bar")
    plt.title("Number of TVs Per Brand")
    plt.xlabel("Brand")
    plt.ylabel("Count")
    plt.savefig("tv_brand_count.png")
    plt.close()

    print("Analysis complete. Graphs saved.")

    # Display charts live
    plt.hist(df["clean_price"])
    plt.title("Price Distribution of TVs")
    plt.xlabel("Price (Rand)")
    plt.ylabel("Frequency")
    plt.show()

    plt.figure()
    df["brand"].value_counts().plot(kind="bar")
    plt.title("Number of TVs Per Brand")
    plt.xlabel("Brand")
    plt.ylabel("Count")
    plt.show()


# --------------------------------------
# RUN EVERYTHING
# --------------------------------------
scrapping_Products("https://www.takealot.com/all?_sb=1&_r=1&_si=c60259fbac8b1729703b1a7ccd2bc536&qsearch=tv")
clean_info = clean_data()
analyze_data(clean_info)
    
