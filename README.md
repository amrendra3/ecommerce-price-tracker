# Price Tracker

A small web app I built in Python to track product prices and send an email when the price falls to my target budget or below it.

I made this as a learning project to practice web scraping, working with a database, and connecting different Python files into one working app. It is currently built to work with [Books to Scrape](https://books.toscrape.com), a practice website made for scraping.

## What it does

- You enter a product URL, a target price and your email address.
- The app fetches the product title and current price from the page.
- The product is saved in a local SQLite database.
- When you click the refresh button, it checks the latest price of every saved product.
- If the price is at or below your target, it sends an alert email.

![App screenshot](screenshot.png)

## Tech used

- Python
- Streamlit (web interface)
- Requests and BeautifulSoup (fetching and reading the web page)
- SQLite3 (storing products)
- smtplib (sending emails through Gmail)

## Project structure

```
price-tracker/
├── app.py          # Streamlit page, connects all the other files
├── scraper.py      # Gets title and price from a product URL
├── database.py     # Saves and reads products using SQLite
├── notifier.py     # Sends the alert email
```

### How the files work together

1. `app.py` sends the URL to `scraper.py`, which returns a dictionary with the title, price and target price.
2. `app.py` gives that dictionary to `database.py` to save it.
3. On refresh, `app.py` fetches the latest price again and updates the database. If the price is within budget, it calls `notifier.py` to send the email.

I wrote and tested each file separately first (each one has a small test block at the bottom), and connected them in `app.py` at the end.

## How to run it

1. Clone the repository and go into the folder.

2. Install the libraries:

   ```
   pip install requests beautifulsoup4 streamlit
   ```

3. Set up the email in `notifier.py`. Open the file and change these two lines:

   ```python
   SENDER_EMAIL = "your_email@gmail.com"
   APP_PASSWORD = "your 16 character app password"
   ```

   This needs a Google **App Password**, not your normal Gmail password. You can create one in your Google account settings (2-step verification must be turned on first).

4. Start the app:

   ```
   streamlit run app.py
   ```

5. Open the link shown in the terminal (usually `http://localhost:8501`).

To try it, paste a book page link from Books to Scrape, for example:
`https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html`

You can also test each file on its own, like `python scraper.py`, `python database.py` or `python notifier.py`.

## Limitations

These are things I know about and want to improve:

- The scraper only works on Books to Scrape. Other shops use different HTML, so the selectors would need to change for each site.
- Prices are checked only when you click the refresh button. It does not run automatically.
- The database only stores the latest price, not a full price history.
- The email is sent every time you refresh while the price is below target, so you can get repeated emails.
- There is no button in the app to delete a product yet.
- The scraper does not handle network errors or missing page elements properly yet.

## What I want to add next

- A delete button for tracked products
- Price history
- Automatic checking with a scheduler (like APScheduler or cron)

## Note

This is a practice project made for learning. Please use the scraper responsibly and only on websites that allow it.
