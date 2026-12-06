from models import Product, Customer, Order
from main import  customers, products
# Search for product with ID
# Using next() with a generator - best for one off searches
def find_product(products, product_id):
    product = next((p for p in products if p["product_id"] == product_id), None)
    
    if product is None:
        raise ValueError(f"Product ID {product_id} does not exist")
    
    return product

# Search for a customer with specified ID
def find_customer(customers, customer_id):
    customer = next((c for c in customers if c["customer_id"] == customer_id), None)
    
    if customer is None:
        raise ValueError(f"Customer ID {customer_id} does not exist")
    
    return customer

# Search for order
def find_order(orders, order_id):
    order = next((o for o in orders if o["order_id"] == order_id), None)
    
    if order is None:
        raise ValueError(f"Order ID {order_id} does not exist")
    
    return order

# Requested items format
requested_items = {
    101: 1,
    102: 2
}
# Create an Order
def create_order(products, customers, orders, order_id, customer_id, requested_items):
    # 1. Validate order ID
    # 1.1 -Invalid order ID
    if isinstance(order_id, bool) or not order_id or not isinstance(order_id, int):
        raise ValueError(f"Invalid order ID: {order_id}")
    # 1.2 Duplicate order ID
    if any(order.order_id == order_id for order in orders):
        raise ValueError(f"Duplicate order IDs")
    
    # 2. - Find customer
    customer = next((c for c in customers if c.customer_id == customer_id), None)
    # 2.1 - Missing customer
    if customer is None:
        raise ValueError(f"Customer ID {customer_id} does not exist")
    # 2.2 - Inactive customer
    if not customer.is_active:
        raise ValueError(f"Customer {customer_id} is inactive")
    
    # 3. - Validate requested items
    # 3.1 - Reject empty orders
    if not requested_items:
        raise ValueError("Requested Order cannot be empty")
    # 3.2 - Invalid quantities
    for product_id , quantity in requested_items.items():
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError(f"Invalid quantity {quantity} for product ID {product_id}")
    
    # 4. Check every product
    # 4.1 - Check all products exists and have sufficient stock before mutation
    product_lookup = {p.product_id: p for p in products}
    validated_items = [] #store (product_object, quantity) pairs
    
    for product_id, quantity in requested_items.items():
        product = product_lookup.get(product_id)
        if product is None:
            raise ValueError(f"Product ID {product_id} does not exist")
        if product.stock < quantity:
            raise ValueError(f"Insufficient stock for {product.name} (requested {quantity}, available {product.stock})")
        validated_items.append((product, quantity))
        
    # ---All validation have passed
    
    # 5. Prepare order snapshot
    order_items = []
    for product, quantity in validated_items:
        snapshot = {
            "product_id": product.product_id,
            "product_name": product.name,
            "unit_price": product.price,
            "quantity": quantity
        }
        order_items.append(snapshot)
    # print(order_items)
    
    # 6. Construct Order object with pending status
    new_order = Order(
        order_id = order_id,
        customer_id = customer_id,
        items = order_items,
        discount_rate = customer.get_discount_rate(),
        tax_rate = Product.tax_rate,
        status="pending"
    )
    
    # Reduce Inventory
    for product, quantity in validated_items:
        product.reduce_stock(quantity)
    
    # Register the order and return it
    orders.append(new_order)
    return new_order

# Highlight order as completed

def complete_order(orders, order_id):
    pass
def cancel_order(products, orders, order_id):
    pass


def restock_category(products, category, quantity=1):
    pass


def search_products(products, **filters):
    pass


def complete_multiple_orders(orders, *order_ids):
    pass