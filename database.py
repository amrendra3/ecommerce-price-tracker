import sqlite3

DB_NAME = "prices.db"

def init_db():
    # Connect to SQLite
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create the products table with columns matching dictionary keys
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            current_price REAL NOT NULL,
            target_price REAL NOT NULL,
            email TEXT NOT NULL,
            url TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()

def save_product(product_data, email):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Pass values safely as a tuple using '?' placeholders to prevent SQL injection
    query = """
        INSERT INTO products (title, current_price, target_price, email, url)
        VALUES (?, ?, ?, ?, ?)
    """
    values = (
        product_data["title"],
        product_data["current_price"],
        product_data["target_price"],
        email,
        product_data["url"]
    )
    
    cursor.execute(query, values)
    conn.commit()
    conn.close()

def get_all_products():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, title, current_price, target_price, email, url FROM products")
    rows = cursor.fetchall()
    conn.close()
    
    # Convert raw SQLite tuples into a List of Dictionaries
    products_list = []
    for row in rows:
        product_dict = {
            "id": row[0],
            "title": row[1],
            "current_price": row[2],
            "target_price": row[3],
            "email": row[4],
            "url": row[5]
        }
        products_list.append(product_dict)
        
    return products_list

def update_price(product_id, new_price):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("UPDATE products SET current_price = ? WHERE id = ?", (new_price, product_id))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()

# Tests Create, Read, Update, and Delete in isolation
if __name__ == "__main__":
    print("1. Initializing database...")
    init_db()
    
    sample_product = {
        "title": "Test Laptop",
        "current_price": 55000.0,
        "target_price": 50000.0,
        "url": "https://example.com/laptop"
    }
    
    print("2. Saving sample product (CREATE)...")
    save_product(sample_product, "student@example.com")
    
    print("3. Reading all products (READ)...")
    items = get_all_products()
    print("Saved Records:", items)
    
    first_id = items[0]["id"]
    print(f"4. Updating price for ID {first_id} (UPDATE)...")
    update_price(first_id, 49500.0)
    print("After Update:", get_all_products())
    
    print(f"5. Deleting test record ID {first_id} (DELETE)...")
    delete_product(first_id)
    print("After Delete:", get_all_products())