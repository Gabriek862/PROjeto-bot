# products/__init__.py

products = [
    {"id": 1, "name": "Produto A", "price": 100.0},
    {"id": 2, "name": "Produto B", "price": 150.0},
    {"id": 3, "name": "Produto C", "price": 200.0},
]

def get_product_list():
    return products

def get_product_details(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None