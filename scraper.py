import requests
from bs4 import BeautifulSoup

def fetch_product_data(url, target_price=50.0):
    # to disguise script as a real web browser using dictionary
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    # Downloads webpage's HTML
    response = requests.get(url, headers=headers)
    
    # Checks if the website loaded successfully (Status Code 200 means OK)
    if response.status_code != 200:
        return None
        
    # Parse HTML to locate title and price tags
    soup = BeautifulSoup(response.text, "html.parser")
    raw_title = soup.find("h1").text
    raw_price = soup.find("p", class_="price_color").text
    
    # Cleaning text and converting price string into float
    clean_title = raw_title.strip()
    clean_price = float(raw_price.strip().replace("£", "").replace("Â", ""))
    
    # Packages everything into a dictionary and return it
    product_data = {
        "title": clean_title,
        "current_price": clean_price,
        "target_price": target_price,
        "alert_triggered": clean_price <= target_price,
        "url": url
    }
    return product_data

# this Only runs when execute scraper.py directly
if __name__ == "__main__":
    test_url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    print("Testing scraper.py...")
    
    result = fetch_product_data(test_url, target_price=55.0)
    
    if result != None:
        print(f"Product Title: {result['title']}")
        print(f"Current Price: {result['current_price']}")
        print(f"Target Budget: {result['target_price']}")
        print(f"Send Alert?: {result['alert_triggered']}")
    else:
        print("Failed to fetch the webpage.")