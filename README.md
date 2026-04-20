# Inventory Management API

## Overview

This project is a full-stack Inventory Management System built using Flask and MySQL. It allows users to manage products through a web interface as well as RESTful APIs. The system supports creating, viewing, updating, and deleting products, along with a clean frontend built using HTML, CSS, and JavaScript.

## Features

* Add new products with name, quantity, and price
* View all products in a structured table
* View detailed information of a single product
* Update product details
* Delete products with confirmation
* Search and filter products
* Responsive frontend interface
* REST API support for CRUD operations

## Tech Stack

* Backend: Python, Flask
* Database: MySQL
* Frontend: HTML, CSS, JavaScript (Jinja2 templates)
* API Testing: Postman

## Project Structure

```id="i8e54k"
inventory-management-system/
│
├── app.py                  # Main Flask application
├── database.py             # MySQL connection logic
├── requirements.txt        # Project dependencies
├── test.py                 # Basic test file
│
├── templates/              # HTML templates
│   ├── index.html          # Homepage / dashboard
│   ├── products.html       # View all products
│   ├── product_detail.html # View single product details
│   ├── create.html         # Add new product
│   ├── edit.html           # Update product
│   └── delete_confirm.html # Delete confirmation page
│
├── __pycache__/            # Compiled Python files
```

## Installation and Setup

### 1. Clone the repository

```id="4rsyij"
git clone https://github.com/anuska2772/Inventory-Management-API.git
cd inventory-management-system
```

### 2. Create a virtual environment

```id="rj83dx"
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```id="j6glht"
pip install -r requirements.txt
```

### 4. Setup MySQL Database

* Install MySQL Server and MySQL Workbench
* Create a database:

```sql id="fp7hvl"
CREATE DATABASE inventory_db;
```

### 5. Create Table

Run the following query in MySQL:

```sql id="8jy5o2"
CREATE TABLE products (
    prod_id INT AUTO_INCREMENT PRIMARY KEY,
    prod_name VARCHAR(100) NOT NULL,
    quantity INT NOT NULL,
    prod_price FLOAT NOT NULL
);
```

### 6. Configure Database Connection

Update your `database.py` file with your MySQL credentials:

```python id="ax51t5"
host = "localhost"
user = "root"
password = "your_password"
database = "inventory_db"
```

### 7. Run the Application

```id="9ggrql"
python app.py
```

The application will run on:

```id="9l3s4s"
http://127.0.0.1:5000
```

## Application Pages

* **Home Page (`/`)**

  * Landing page of the application

* **Products Page (`/products`)**

  * Displays all products in a table format

* **Product Detail Page (`/products/<prod_id>`)**

  * Shows detailed information of a specific product

* **Create Product (`/products/create`)**

  * Form to add a new product

* **Edit Product (`/products/edit/<prod_id>`)**

  * Form to update product details

* **Delete Product (`/products/delete/<prod_id>`)**

  * Confirmation page before deletion

## API Endpoints

### Get all products

GET /products

### Get single product

GET /products/<id>

### Create product

POST /products
Request body:

```json id="hpl7rt"
{
  "name": "Product Name",
  "quantity": 10,
  "price": 100.0
}
```

### Update product

PUT /products/<id>
Request body:

```json id="nq9l1o"
{
  "name": "Updated Name",
  "quantity": 20,
  "price": 150.0
}
```

### Delete product

DELETE /products/<id>

## Testing

Run the test file using:

```id="8tw9a9"
pytest
```

## Future Improvements

* Add authentication and user roles
* Improve UI/UX design
* Add pagination for large datasets
* Implement backend validation
* Deploy on cloud platforms

## Author

Anuska Chatterjee

GitHub Link: https://github.com/anuska2772
