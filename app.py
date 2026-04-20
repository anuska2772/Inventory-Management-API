from flask import Flask, render_template, request, redirect, url_for, jsonify
from database import get_connection
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Homepage 
@app.route("/")
def home():
    return render_template("index.html")

# View all products 
@app.route("/products")
def products_page():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    conn.close()
    return render_template("products.html", products=products)

# View one product 
@app.route("/products/<int:prod_id>")
def product_detail(prod_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE prod_id = %s", (prod_id,))
    product = cursor.fetchone()
    conn.close()
    if product is None:
        return "Product not found", 404
    return render_template("product_detail.html", product=product)

# Create product form 
@app.route("/products/create", methods=["GET", "POST"])
def create_product():
    if request.method == "POST":
        name  = request.form["prod_name"]
        qty   = request.form["quantity"]
        price = request.form["prod_price"]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (prod_name, quantity, prod_price) VALUES (%s, %s, %s)",
            (name, int(qty), float(price))
        )
        conn.commit()
        conn.close()
        return redirect(url_for("products_page"))
    return render_template("create.html")

# Edit product 
@app.route("/products/<int:prod_id>/edit", methods=["GET", "POST"])
def edit_product(prod_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == "POST":
        name  = request.form["prod_name"]
        qty   = request.form["quantity"]
        price = request.form["prod_price"]
        cursor.execute(
            "UPDATE products SET prod_name=%s, quantity=%s, prod_price=%s WHERE prod_id=%s",
            (name, int(qty), float(price), prod_id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("products_page"))
    cursor.execute("SELECT * FROM products WHERE prod_id = %s", (prod_id,))
    product = cursor.fetchone()
    conn.close()
    if product is None:
        return "Product not found", 404
    return render_template("edit.html", product=product)

# Delete product 
@app.route("/products/<int:prod_id>/delete", methods=["GET", "POST"])
def delete_product(prod_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == "POST":
        cursor.execute("DELETE FROM products WHERE prod_id = %s", (prod_id,))
        conn.commit()
        conn.close()
        return redirect(url_for("products_page"))
    cursor.execute("SELECT * FROM products WHERE prod_id = %s", (prod_id,))
    product = cursor.fetchone()
    conn.close()
    if product is None:
        return "Product not found", 404
    return render_template("delete_confirm.html", product=product)



@app.route("/api/products", methods=["GET"])
def api_get_products():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    conn.close()
    return jsonify(products)

@app.route("/api/products/<int:prod_id>", methods=["GET"])
def api_get_product(prod_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE prod_id = %s", (prod_id,))
    product = cursor.fetchone()
    conn.close()
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

if __name__ == "__main__":
    app.run(debug=True)