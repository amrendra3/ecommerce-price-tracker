import streamlit as st
import scraper
import database
import notifier

# Initialize the database when the app loads
database.init_db()

# Build the Web Page Header
st.set_page_config(page_title="Price Tracker", page_icon="📈")
st.title("📈 E-Commerce Price Tracker")
st.write("Track products and get email alerts when they drop below your budget!")

# Add a New Product (User Input Form)
st.header("1. Add a Product to Track")
with st.form("add_product_form"):
    url_input = st.text_input("Product URL (e.g., Books to Scrape)")
    budget_input = st.number_input("Target Budget", min_value=0.0, format="%.2f")
    email_input = st.text_input("Alert Email Address")
    submit_button = st.form_submit_button("Start Tracking")

    if submit_button:
        if url_input and email_input:
            st.info("Fetching product details...")
            
            # Call scraper.py
            product_data = scraper.fetch_product_data(url_input, budget_input)
            
            if product_data != None:
                # Call database.py
                database.save_product(product_data, email_input)
                st.success(f"Successfully added: {product_data['title']}")
            else:
                st.error("Failed to fetch product. Check the URL.")
        else:
            st.warning("Please provide a URL and an Email Address.")

# View and Refresh Tracked Products
st.header("2. Your Tracked Products")

# Fetch the List of Dictionaries from database.py
products = database.get_all_products()

if len(products) > 0:
    # Dictionary into web table by streamlit
    st.dataframe(products)
    
    # Button to trigger a manual price check
    if st.button("🔄 Refresh All Prices & Send Alerts"):
        st.info("Checking for price drops...")
        
        # Loop through every saved product
        for item in products:
            # Call scraper.py for the latest price
            latest_data = scraper.fetch_product_data(item["url"], item["target_price"])
            
            if latest_data != None:
                # Update database if the price changed
                if latest_data["current_price"] != item["current_price"]:
                    database.update_price(item["id"], latest_data["current_price"])
                
                # Check the boolean in scraper.py
                if latest_data["alert_triggered"] == True:
                    st.warning(f"Price Drop Detected for {latest_data['title']}! Sending email...")
                    
                    # Call notifier.py
                    success = notifier.send_price_alert(item["email"], latest_data)
                    if success:
                        st.success(f"Alert sent to {item['email']}")
                    else:
                        st.error("Failed to send email.")
                        
        st.success("Refresh complete! Table updated.")
else:
    st.info("No products tracked yet. Add one above!")