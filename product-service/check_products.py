import sqlite3

conn = sqlite3.connect('products.db')
products = conn.execute("SELECT id, name, image_url FROM products").fetchall()
conn.close()

for p in products:
    print(f"[{p[0]}] {p[1]} --> {p[2]}")
