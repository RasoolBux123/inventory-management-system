
CREATE TABLE products (

    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(100),
    price INT,
    stock_quantity INT

);


CREATE TABLE sales (

    sales_id SERIAL PRIMARY KEY,
    product_id INTEGER REFERENCES products(product_id) ON DELETE CASCADE,
    quantity_sold INTEGER NOT NULL,
    total_amount NUMERIC(10,2) NOT NULL,
    sale_datetime TIMESTAMP DEFAULT CURRENT_TIMESTAMP


);


SELECT * FROM products;

SELECT * FROM sales;