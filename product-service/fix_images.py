import sqlite3

conn = sqlite3.connect('products.db')

# Fix Matte Liquid Lipstick Set (id=25)
conn.execute("UPDATE products SET image_url='https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=600' WHERE id=25")

# Fix Aloe Vera Gel (id=28)
conn.execute("UPDATE products SET image_url='https://images.unsplash.com/photo-1540555700478-4be289fbecef?w=600' WHERE id=28")

conn.commit()
conn.close()
print("Done! Images updated for Lipstick Set and Aloe Vera Gel.")
