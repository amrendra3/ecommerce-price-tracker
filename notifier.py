import smtplib
from email.message import EmailMessage

# Replace with your Gmail address and 16-character Google App Password
SENDER_EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your 16 character app password"

def send_price_alert(receiver_email, product_data):
    # Build the email message using f-strings and dictionary values
    msg = EmailMessage()
    msg["Subject"] = f"Price Drop Alert: {product_data['title']}"
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email

    body = f"""
    Good news! A product you are tracking just hit your target budget.

    Product: {product_data['title']}
    Current Price: {product_data['current_price']}
    Your Target Price: {product_data['target_price']}
    Buy Link: {product_data['url']}
    """
    msg.set_content(body)

    # Connect securely to Gmail's SMTP server and send the email
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(msg)
        return True
    except Exception as error:
        print(f"Email Error: {error}")
        return False

# Runs only when testing notifier.py directly
if __name__ == "__main__":
    test_product = {
        "title": "A Light in the Attic",
        "current_price": 51.77,
        "target_price": 55.0,
        "url": "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    }

    print("Testing notifier.py...")
    success = send_price_alert(SENDER_EMAIL, test_product)

    if success == True:
        print("SUCCESS: Check your inbox for the price alert email!")
    else:
        print("FAILED: Check your SENDER_EMAIL and APP_PASSWORD settings.")