from models import Product, Customer, Order

product_records = [
    {
        "product_id": 101,
        "name": "Laptop",
        "category": "Computers",
        "price": 65000,
        "stock": 5
    },
    {
        "product_id": 102,
        "name": "Mouse",
        "category": "Accessories",
        "price": 1500,
        "stock": 20
    },
    {
        "product_id": 103,
        "name": "Keyboard",
        "category": "Accessories",
        "price": 3500,
        "stock": 10
    },
    {
        "product_id": 104,
        "name": "Monitor",
        "category": "Displays",
        "price": 25000,
        "stock": 4
    },
    {
        "product_id": 105,
        "name": "Headphones",
        "category": "Audio",
        "price": 4500,
        "stock": 0
    }
]

customer_records = [
    {
        "customer_id": 201,
        "name": "Alex",
        "email": "alex@example.com",
        "membership": "premium",
        "is_active": True
    },
    {
        "customer_id": 202,
        "name": "Mary",
        "email": "mary@example.com",
        "membership": "vip",
        "is_active": True
    },
    {
        "customer_id": 203,
        "name": "John",
        "email": "john@example.com",
        "is_active": True
    },
    {
        "customer_id": 204,
        "name": "Sarah",
        "email": "sarah@example.com",
        "membership": "premium",
        "is_active": False
    }
]

# Create product objects
products = [
    Product.from_dict(record) for record in product_records
    ]

# Create customer objects
customers = [
    Customer.from_dict(record) for record in customer_records
    ]

# Retrieve available products
available_products = list(
    filter(lambda product: product.is_available(), products)
    )

# Extract available products names
product_names = [
    product.name for product in available_products
    ]

# Map product IDs to objects
product_lookup = {
    product.product_id: product
    for product in products
}

# Extract unique categories
categories = {
    product.category for product in products
    }

# Sord products by price descending order
sorted_by_price = [
    product.name for product in sorted(
        available_products, key=lambda product: product.price, reverse=True
        )
    ]

# Convert customer to dictionaries
customers_data = list(
    map(
        lambda customer: customer.to_dict(), customers
        )
    )

# Map products id to stock quantities
product_id_lookup = list(
    zip(
        (product.product_id for product in products),
        (p.stock for p in products)
        )
    )

# Total available stock
total_available_stock = sum(
    product.stock for product in products
    )

# Calculate totol inventory value
total_inventory_value = round(
    sum(
        product.calculate_inventory_value() for product in products)
    , 2
    )

# print(f"Total Inventory Value: {Product.currency} {total_inventory_value:,.2f}")