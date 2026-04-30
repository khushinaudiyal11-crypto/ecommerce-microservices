import sqlite3

# Unsplash images mapped by product name keywords
images = {
    # Fashion
    "Silk Evening Wrap":       "https://images.unsplash.com/photo-1585487000160-6ebcfceb0d03?w=600",
    "Noir Leather Tote":       "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600",
    "Cashmere Robe":           "https://images.unsplash.com/photo-1617952236317-0bd127407984?w=600",
    "Silk Evening Gown":       "https://images.unsplash.com/photo-1566174053879-31528523f8ae?w=600",
    "Leather Jacket":          "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=600",
    "Denim Jacket":            "https://images.unsplash.com/photo-1542272604-787c3835535d?w=600",
    "Cotton T-Shirt Pack":     "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600",
    "Designer Sneakers":       "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600",
    "Wool Winter Coat":        "https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=600",
    "Formal Blazer":           "https://images.unsplash.com/photo-1507679799987-c73779587ccf?w=600",
    "Casual Chinos":           "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=600",
    "Silk Scarf":              "https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=600",

    # Electronics
    "Smartphone Pro X":        "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600",
    "Wireless Luxury Buds":    "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600",
    "Wire Less Noise":         "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600",
    "Smart Watch":             "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600",
    "4K Ultra HD Smart TV":    "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=600",
    "Bluetooth Speaker":       "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600",
    "Smart Home Security":     "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=600",
    "Wireless Keyboard":       "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600",

    # Beauty
    "Rose Serum":              "https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=600",
    "Vitamin C Face Serum":    "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=600",
    "Hydrating Face":          "https://images.unsplash.com/photo-1596755389378-c31d21fd1273?w=600",
    "Matte Liquid Lipstick":   "https://images.unsplash.com/photo-1586495777744-4e6232bf2f9a?w=600",
    "Herbal Hair Oil":         "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=600",
    "Charcoal Face Mask":      "https://images.unsplash.com/photo-1598440947619-2c35fc9aa908?w=600",
    "Aloe Vera Gel":           "https://images.unsplash.com/photo-1611080626919-7cf5a9dbab12?w=600",
    "Makeup Brush Set":        "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=600",

    # Home
    "Marble Desk Clock":       "https://images.unsplash.com/photo-1563861826100-9cb868fdbe1c?w=600",
    "Ceramic Dinner Set":      "https://images.unsplash.com/photo-1603199506016-b9a594b593c0?w=600",
    "Soft Cotton Bedsheet":    "https://images.unsplash.com/photo-1631049307264-da0ec9d70304?w=600",
    "Decorative Wall Clock":   "https://images.unsplash.com/photo-1563861826100-9cb868fdbe1c?w=600",
    "Kitchen Storage":         "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=600",
    "Non-Stick Cookware":      "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=600",
    "Non-Stick":               "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=600",
    "Cookware":                "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=600",
    "Frying Pan":              "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=600",
    "Table Lamp":              "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600",
    "Indoor Plant":            "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=600",
}

# Category fallback images
category_fallbacks = {
    "Fashion":     "https://images.unsplash.com/photo-1445205170230-053b83016050?w=600",
    "Electronics": "https://images.unsplash.com/photo-1468495244123-6c6c332eeece?w=600",
    "Beauty":      "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=600",
    "Home":        "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=600",
    "Wellness":    "https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=600",
}

def get_image(name, category):
    for keyword, url in images.items():
        if keyword.lower() in name.lower():
            return url
    return category_fallbacks.get(category, "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=600")

conn = sqlite3.connect('products.db')
cursor = conn.cursor()

products = cursor.execute("SELECT id, name, category FROM products").fetchall()

updated = 0
for product_id, name, category in products:
    url = get_image(name, category)
    cursor.execute("UPDATE products SET image_url = ? WHERE id = ?", (url, product_id))
    print(f"✓ [{product_id}] {name} → {url[:50]}...")
    updated += 1

conn.commit()
conn.close()
print(f"\nDone! Updated {updated} products with images.")
