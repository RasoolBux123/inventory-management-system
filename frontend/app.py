import streamlit as st
import requests


# =========================
# ⚙️ BACKEND API URL
# =========================
API = "http://127.0.0.1:8000"

st.set_page_config(page_title="Smart Inventory System", layout="wide")

st.title("Smart Inventory & Sales Management System")


# =========================
# 📌 SIDEBAR MENU
# =========================
menu = st.sidebar.selectbox(
    "📂 Menu",
    [
        "View Products",
        "Add Product",
        "Update Product",
        "Delete Product",
        "Make Sale",
        "Sales Summary",
        "Low Stock Report"
    ]
)


# =========================
# 📋 VIEW PRODUCTS
# =========================
if menu == "View Products":
    st.subheader("All Products")

    res = requests.get(API + "/products/")
    data = res.json()

    st.table(data)


# =========================
# ➕ ADD PRODUCT
# =========================
elif menu == "Add Product":
    st.subheader("➕ Add New Product")

    name = st.text_input("Product Name")
    category = st.text_input("Category")
    price = st.number_input("Price", min_value=0)
    stock = st.number_input("Stock Quantity", min_value=0)

    if st.button("Add Product"):
        payload = {
            "product_name": name,
            "category": category,
            "price": price,
            "stock_quantity": stock
        }

        res = requests.post(API + "/products/", json=payload)
        st.success(res.json())


# =========================
# ✏️ UPDATE PRODUCT
# =========================
elif menu == "Update Product":
    st.subheader("Update Product")

    pid = st.number_input("Product ID", min_value=1)

    name = st.text_input("New Name")
    category = st.text_input("New Category")
    price = st.number_input("New Price", min_value=0)
    stock = st.number_input("New Stock", min_value=0)

    if st.button("Update"):
        payload = {
            "product_name": name,
            "category": category,
            "price": price,
            "stock_quantity": stock
        }

        res = requests.put(f"{API}/products/{pid}", json=payload)
        st.success(res.json())


# =========================
# ❌ DELETE PRODUCT
# =========================
elif menu == "Delete Product":
    st.subheader("Delete Product")

    pid = st.number_input("Product ID", min_value=1)

    if st.button("Delete"):
        res = requests.delete(f"{API}/products/{pid}")
        st.success(res.json())


# =========================
# 💰 MAKE SALE
# =========================
elif menu == "Make Sale":
    st.subheader("Make Sale")

    pid = st.number_input("Product ID", min_value=1)
    qty = st.number_input("Quantity", min_value=1)

    if st.button("Sell"):
        payload = {
            "product_id": pid,
            "quantity_sold": qty
        }

        res = requests.post(API + "/sales/", json=payload)

        if res.status_code == 200:
            st.success("Sale Successful")
            st.json(res.json())
        else:
            st.error(res.json())


# =========================
# 📊 SALES SUMMARY
# =========================
elif menu == "Sales Summary":
    st.subheader("Sales Summary Report")

    res = requests.get(API + "/report/sales-summary/")
    data = res.json()

    st.metric("Total Sales", data["total_sales"])
    st.metric("Total Revenue", data["total_revenue"])
    st.metric("Total Products", data["total_products"])

    st.write("🏆 Top Product:")
    st.json(data["top_product"])


# =========================
# ⚠️ LOW STOCK REPORT
# =========================
elif menu == "Low Stock Report":
    st.subheader("⚠️ Low Stock Products")

    threshold = st.number_input("Stock Threshold", min_value=1, value=5)

    if st.button("Check"):
        res = requests.get(f"{API}/report/low-stock/{threshold}")
        data = res.json()

        st.table(data)