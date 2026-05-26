from fastapi import FastAPI, HTTPException

from schema import (
    insert_product,
    fetch_products,
    fetch_product_by_id,
    update_product,
    delete_product,
    insert_sale,
    fetch_sales
)

app = FastAPI()


# =========================
# 🏠 HOME
# =========================
@app.get("/")
def home():
    return {"message": "Smart Inventory API Running"}


# =========================
# 📦 ADD PRODUCT
# =========================
@app.post("/products/")
def add_product(product: dict):

    if product["price"] <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")

    if product["stock_quantity"] < 0:
        raise HTTPException(status_code=400, detail="Stock cannot be negative")

    if product["product_name"] == "":
        raise HTTPException(status_code=400, detail="Product name required")

    insert_product(product)
    return {"message": "Product added successfully"}


# =========================
# 📋 GET ALL PRODUCTS
# =========================
@app.get("/products/")
def get_products():
    return fetch_products()


# =========================
# 🔍 GET PRODUCT BY ID
# =========================
@app.get("/products/{product_id}")
def get_product(product_id: int):

    product = fetch_product_by_id(product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


# =========================
# ✏️ UPDATE PRODUCT
# =========================
@app.put("/products/{product_id}")
def edit_product(product_id: int, product: dict):

    existing = fetch_product_by_id(product_id)

    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    update_product(product_id, product)

    return {"message": "Product updated successfully"}


# =========================
# ❌ DELETE PRODUCT
# =========================
@app.delete("/products/{product_id}")
def remove_product(product_id: int):

    existing = fetch_product_by_id(product_id)

    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    delete_product(product_id)

    return {"message": "Product deleted successfully"}


# =========================
# 💰 MAKE SALE
# =========================
@app.post("/sales/")
def make_sale(data: dict):

    product_id = data["product_id"]
    quantity = data["quantity_sold"]

    product = fetch_product_by_id(product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product["stock_quantity"] < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    total = product["price"] * quantity

    # update stock manually
    product["stock_quantity"] -= quantity
    update_product(product_id, {
        "product_name": product["product_name"],
        "category": product["category"],
        "price": product["price"],
        "stock_quantity": product["stock_quantity"]
    })

    insert_sale(product_id, quantity, total)

    return {
        "product_name": product["product_name"],
        "price": product["price"],
        "quantity_sold": quantity,
        "total_bill": total,
        "remaining_stock": product["stock_quantity"]
    }


# =========================
# 📊 SALES REPORT
# =========================
@app.get("/sales/")
def get_sales():
    return fetch_sales()


# =========================
# 📈 SALES SUMMARY
# =========================
@app.get("/report/sales-summary/")
def sales_summary():

    sales = fetch_sales()
    products = fetch_products()

    total_sales = len(sales)
    total_revenue = sum(s["total_amount"] for s in sales)

    top_product = None
    if sales:
        product_count = {}

        for s in sales:
            pid = s["product_id"]
            product_count[pid] = product_count.get(pid, 0) + s["quantity_sold"]

        top_product_id = max(product_count, key=product_count.get)
        top_product = fetch_product_by_id(top_product_id)

    return {
        "total_sales": total_sales,
        "total_revenue": total_revenue,
        "total_products": len(products),
        "top_product": top_product
    }


# =========================
# ⚠️ LOW STOCK REPORT
# =========================
@app.get("/report/low-stock/{threshold}")
def low_stock(threshold: int):

    products = fetch_products()

    low_stock_items = [
        p for p in products if p["stock_quantity"] < threshold
    ]

    return low_stock_items