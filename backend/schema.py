from database import conn, cur

# =========================
# ➕ INSERT PRODUCT
# =========================
def insert_product(product):

    query = """
        INSERT INTO products (product_name, category, price, stock_quantity)
        VALUES (%s, %s, %s, %s)
    """

    cur.execute(query, (
        product["product_name"],
        product["category"],
        product["price"],
        product["stock_quantity"]
    ))

    conn.commit()


# =========================
# 📋 GET ALL PRODUCTS
# =========================
def fetch_products():

    query = "SELECT * FROM products"
    cur.execute(query)

    rows = cur.fetchall()

    data = []

    for row in rows:
        data.append({
            "product_id": row[0],
            "product_name": row[1],
            "category": row[2],
            "price": (row[3]),
            "stock_quantity": row[4]
        })

    return data


# =========================
# 🔍 GET PRODUCT BY ID
# =========================
def fetch_product_by_id(product_id):

    query = "SELECT * FROM products WHERE product_id = %s"
    cur.execute(query, (product_id,))

    row = cur.fetchone()

    if row:
        return {
            "product_id": row[0],
            "product_name": row[1],
            "category": row[2],
            "price": (row[3]),
            "stock_quantity": row[4]
        }

    return None


# =========================
# ✏️ UPDATE PRODUCT
# =========================
def update_product(product_id, product):

    query = """
        UPDATE products
        SET product_name = %s,
            category = %s,
            price = %s,
            stock_quantity = %s
        WHERE product_id = %s
    """

    cur.execute(query, (
        product["product_name"],
        product["category"],
        product["price"],
        product["stock_quantity"],
        product_id
    ))

    conn.commit()

    return cur.rowcount


# =========================
# ❌ DELETE PRODUCT
# =========================
def delete_product(product_id):

    query = "DELETE FROM products WHERE product_id = %s"

    cur.execute(query, (product_id,))
    conn.commit()

    return cur.rowcount


# =========================
# 💰 MAKE SALE
# =========================
def insert_sale(product_id, quantity_sold, total_amount):

    query = """
        INSERT INTO sales (product_id, quantity_sold, total_amount)
        VALUES (%s, %s, %s)
    """

    cur.execute(query, (product_id, quantity_sold, total_amount))
    conn.commit()


# =========================
# 📊 FETCH SALES
# =========================
def fetch_sales():

    query = "SELECT * FROM sales"
    cur.execute(query)

    rows = cur.fetchall()

    data = []

    for row in rows:
        data.append({
            "sale_id": row[0],
            "product_id": row[1],
            "quantity_sold": row[2],
            "total_amount": (row[3]),
            "sale_datetime": row[4]
        })

    return data