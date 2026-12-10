import math
# ===============================
# PRODUCT CLASS
# ===============================

class Product:
    
    # class attributes
    store_name = "TechStore"
    currency = "KES"
    tax_rate = 0.16
    total_products = 0
    
    def __init__(self, product_id, name, category, price, stock):
        
        if not self.is_valid_id(product_id):
            raise ValueError("Product ID must be positive Whole number")
        
        if not self.is_valid_name(name):
            raise ValueError("Product Name must have atleast 3 letters")
        
        if not self.is_valid_category(category):
            raise ValueError("Product category cannot have spaces in between")
        
        if not self.is_valid_price(price):
            raise ValueError("Enter a valid product price")
        
        if not self.is_valid_stock(stock):
            raise ValueError("Enter a valid stock number")
        
        # Instance attributes
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock
        
        # Increment the number of products
        Product.total_products += 1
        
    # INSTANCE METHODS
    def display_info(self):
        """Return formated product details."""
        return (
                f"Product ID: {self.product_id}\n"
                f"Product Name: {self.name}\n"
                f"Category: {self.category}\n"
                f"Price: {self.currency} {self.price:,.2f}\n"
                f"Stock: {self.stock}\n"
        )
    
    def is_available(self):
        """Checks whether stock is greater than 0."""
        return self.stock > 0
    
    def reduce_stock(self, quantity = 1):
        """Reduces available stock."""
        
        if not self.is_valid_quantity(quantity):
            raise ValueError("Enter a valid number of stock")
        
        if quantity > self.stock:
            raise ValueError("Stock cannot be reduced to negative")
        
        self.stock -= quantity
        
    def add_stock(self, quantity = 1):
        """Increase available stock."""
        
        if not self.is_valid_quantity(quantity):
            raise ValueError("Enter a valid number of stock")
        
        self.stock += quantity
    
    def update_price(self, price):
        """Validate and update price.""" 
        
        if not self.is_valid_price(price):
            raise ValueError("Enter a valid product price")
        
        self.price += price
    
    def calculate_inventory_value(self):
        """Return price multiplied by stock."""
        return self.price * self.stock
    
    def calculate_price_with_tax(self):
        """Return unit price including tax."""
        return self.price * (1 + self.tax_rate)
    
    def to_dict(self):
        """Convert object into a dictionary."""
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "stock": self.stock
        }
    
    
    # CLASS METHODS
    @classmethod
    def from_dict(cls, data):
        """Create a product from a dictionary."""
        return cls(
            data['product_id'],
            data['name'],
            data['category'],
            data['price'],
            data['stock']
        )
    
    @classmethod
    def update_tax_rate(cls, rate):
        """Validate and update shared tax rate."""
        
        if not 0 < rate < 1:
            raise ValueError("Tax rate should be between 0 and 1")
        
        cls.tax_rate = rate
    
    @classmethod
    def get_total_products(cls):
        """Returns total created product"""
        return cls.total_products
    
    # STATIC METHODS
    @staticmethod
    def is_valid_id(value):
        """checks if the ID is positive integer."""
        return(
            isinstance(value, int) and 
            not isinstance(value, bool)and
            value >= 0
        )
    
    @staticmethod
    def is_valid_name(name):
        """Check if name is String containing atleast 3 non-whitespace characters."""
        return (
            isinstance(name, str) and 
            len(name) >= 3 and 
            not any(char.isspace() for char in name.strip())
            )
    
    @staticmethod
    def is_valid_price(price):
        """checks if price is nonnegative integer or float and is finity."""
        return(
            isinstance(price, (int, float)) and
            not isinstance(price, bool) and
            math.isfinite(price) and
            price >= 0 
        )
    
    @staticmethod
    def is_valid_stock(stock):
        "Checks if stock is positive."
        return(
            isinstance(stock, int) and
            not isinstance(stock, bool) and
            stock >= 0
        )
    
    @staticmethod
    def is_valid_quantity(quantity):
        """Return true if quantity is positive."""
        return(
            isinstance(quantity, int) and
            not isinstance(quantity, bool)
            and quantity > 0
        )
    
    @staticmethod
    def is_valid_category(category):
        "Checks if category is nonempty string."
        return(
            isinstance(category, str) and
            not any(char.isspace() for char in category.strip())
        )    
        
        
# ================================
# CUSTOMER MODEL
# ================================

class Customer:
    # class attributes
    total_customer = 0
    allowed_memberships = ("regular", "premium", "vip")
    membership_discounts = {"regular": 0, "premium": 5, "vip": 10}
    def __init__(self, customer_id, name, email, membership="regular", is_active=True):

        if not self.is_valid_customer_id(customer_id):
            raise ValueError("Please enter a valid customer ID")
        
        if not self.is_valid_name(name):
            raise ValueError("Please enter a valid customer name")
        
        if not self.is_valid_email(email):
            raise ValueError("Please enter a valid email")
        
        if not self.is_valid_membership(membership):
            raise ValueError("Please enter a valid membership")
        
        if not self.is_valid_bool(is_active):
            raise ValueError("Please enter a valid active status")
        # Instance attributes
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.membership = membership
        self.is_active = is_active
        
        # Increment customers
        Customer.total_customer += 1
        
    # INSTANCE METHODS
    def display_info(self):
        """Return a formated customer details."""
        return(
            f"Customer ID: {self.customer_id}\n"
            f"Customer Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Membership: {self.membership}\n"
            f"Active Status: {self.is_active}\n"
        )    
    
    def activate(self):
        """Activate customer status."""
        self.is_active = True
        
    def deactivate(self):
        """Deactivate customer status."""
        self.is_active = False
    
    def update_email(self, email):
        """Update customer email."""
        if not self.is_valid_email(email):
            raise ValueError("Please enter a valid email")
        
        self.email = email
        
    def change_membership(self, membership):
        """Change customer membership."""
        if not self.is_valid_membership(membership):
            raise ValueError("Please enter a valid membership")
        
        self.membership = membership
        
    def get_discount_rate(self):
        """Returns customer discount rate."""
        discount_rate = 0
        for rate, value in self.membership_discounts.items():
            if rate == self.membership:
                discount_rate = value
        return discount_rate
    
    def to_dict(self):
        """Convert object data to dictionary."""
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "membership": self.membership,
            "is_active": self.is_active
        }
    
    # CLASS METHODS
    @classmethod
    def from_dict(cls, data):
        """Create a customer form a dictionary."""
        return cls(
            data["customer_id"],
            data["name"],
            data["email"],
            data.get("membership", "regular"),
            data.get("is_active", True)
        )
    
    @classmethod
    def get_total_customers(cls):
        """Returns total customers."""
        return cls.total_customer()
    
    @classmethod
    def update_membership_discount(cls, membership, rate):
        """Checks if membership and rate are valid."""
        if not cls.is_valid_membership(membership):
            raise ValueError("Please enter a valid membership")
        
        if not cls.is_valid_discount_rate(rate):
            raise ValueError("Please enter a valid discount rate")
        
        cls.membership_discounts[membership] = rate
    
    @classmethod
    def is_valid_membership(cls, membership):
        """Checks if membership is valid."""
        return (
            isinstance(membership, str) and 
            membership in cls.allowed_memberships
        )
        
    # STATIC METHODS
    @staticmethod
    def is_valid_email(email):
        """Checks true if the email is correct."""
        if not isinstance(email, str):
            return False
        
        if email.count("@") != 1:
            return False
        
        local_part, domain = email.split("@")
        
        return (
            bool(local_part) and
            "." in domain and
            not any(char.isspace() for char in email)
            )
    
    @staticmethod
    def is_valid_name(name):
        """Checks if name is valid."""
        return (
            isinstance(name, str) and
            not any(char.isspace() for char in name.strip())
            )
        
    @staticmethod
    def is_valid_customer_id(value):
        """Checks if the customer ID is valid."""
        return (
            isinstance(value, int) and 
            value > 1
        )
    
    @staticmethod
    def is_valid_bool(value):
        """Checks if the activation status is bool."""
        return isinstance(value, bool)
    
    @staticmethod
    def is_valid_discount_rate(value):
        """Checks if the discount rate is valid."""
        return (
            isinstance(value, (int, float)) and
            0 <= value <= 100
        )


# ====================================
# ORDER MODEL
# ===================================

class Order:
    # class attributes
    total_orders = 0
    allowed_statuses = ("pending", "completed", "cancelled")
    

    
    def __init__(self, order_id, customer_id, items, discount_rate, tax_rate, status="pending"):
        if not self.is_valid_order_id(order_id):
            raise ValueError("Please enter valid order ID")
        
        if not self.is_valid_customer_id(customer_id):
            raise ValueError("Please enter a valid customer ID")
        
        if not self.is_valid_item(items):
            raise ValueError("Invalid Product details")
        
        if not self.is_valid_discount(discount_rate):
            raise ValueError("Please enter a valid discount rate")
        
        if not self.is_valid_tax(tax_rate):
            raise ValueError("Please enter a valid tax rate")
        
        if not self.is_valid_status(status):
            raise ValueError("Please enter valid Order status")
        
        # Instance attributes
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
        self.discount_rate = discount_rate
        self.tax_rate = tax_rate
        self.status = status
        
        # Increment orders
        Order.total_orders += 1
        
    # INSTANCE METHODS
    def calculate_subtotal(self):
        """Sum item prices multiplied by quantities."""
        return round(sum([item["unit_price"] * item["quantity"] for item in self.items]), 2)
    
    def calculate_discount(self):
        """Calculate discount amount."""
        return round(self.calculate_subtotal() * self.discount_rate/100, 2)
    
    def calculate_tax(self):
        """Calculate tax on discount subtotal."""
        return round((self.calculate_subtotal() - self.calculate_discount()) * self.tax_rate, 2)
    
    def calculate_total(self):
        """Calculate final payable amount."""
        return round(self.calculate_subtotal() - self.calculate_discount() + self.calculate_tax(), 2)
    
    def get_total_quantity(self):
        """Count all units in the order."""
        total_quantity = 0
        for quantity in self.items:
            total_quantity += quantity["quantity"]
            
        return total_quantity
    
    def complete(self):
        """Change pending order to complete."""
        if self.status == "completed" or self.status == "cancelled":
            raise ValueError("Order already completed")
        self.status = "completed"
    
    def cancel(self):
        """Change pending order to cancelled."""
        if self.status == "completed" or self.status == "cancelled":
            raise ValueError("Order already been cancelled")
        self.status = "cancelled"
    
    def display_info(self):
        """Return formatted order information."""
        return (
            f"Order ID: {self.order_id}\n"
            f"Customer ID: {self.customer_id}\n"            
            f"Discount Rate: {self.discount_rate}\n"
            f"Tax Rate: {self.tax_rate}\n"
            f"Total amount: {self.calculate_total()}"
        )
    
    def to_dict(self):
        """Serialize order data."""
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "items": self.items,
            "discount_rate": self.discount_rate,
            "tax_rate": self.tax_rate,
            "status": self.status
        }
    
    # CLASS METHODS
    @classmethod
    def from_dict(cls, data):
        """Deserialize order data."""
        return cls(
            data["order_id"],
            data["customer_id"],
            data["items"],
            data["discount_rate"],
            data["tax_rate"],
            data.get("status", "pending")
        )
    
    @classmethod
    def get_total_orders(cls):
        """Returns the total orders."""
        return cls.total_orders
    
    @classmethod
    def is_valid_status(cls, status):
        """Validate order status"""
        return (
            isinstance(status, str) and
            status in cls.allowed_statuses
        )
    
    # STATIC METHODS
    @staticmethod
    def is_valid_item(item):
        """Validate if items are valid."""
        # validate its a list
        if not isinstance(item, list):
            return False
        
        # Validate the list is not empty
        if not item:
            return False
        # make sure no repetation of product id
        product_ids = [id['product_id'] for id in item]
        has_repeats = len(product_ids) != len(set(product_ids))
        all_valid_id = all(id > 0 for id in product_ids)
        
        required_keys = {"product_id", "product_name", "unit_price", "quantity"}
        all_valid_keys = all(required_keys <= i.keys() for i in item)
        
        # Make sure price is nonenegative
        prices = [price["unit_price"] for price in item]
        all_valid_price = all(price >= 0 for price in prices)
        
        quantities = [quantity["quantity"] for quantity in item]
        all_valid_quantity = all(quantity >= 0 for quantity in quantities)
        
        return( 
               not has_repeats and
               all_valid_keys and 
               all_valid_price and 
               all_valid_id and 
               all_valid_quantity 
        )
    @staticmethod
    def is_valid_discount(rate):
        """validate if discount rate is valid."""
        return (
            isinstance(rate, (int, float)) and
            not isinstance(rate, bool) and
            0 <= rate <= 100
        )
    
    @staticmethod
    def is_valid_tax(rate):
        """Validate if tax rate is valid."""
        return (
            isinstance(rate, (int, float)) and
            not isinstance(rate, bool) and
            0 <= rate <= 1
        )
    
    @staticmethod
    def is_valid_order_id(value):
        """Validate the order ID"""
        return (
            isinstance(value, int) and
            not isinstance(value, bool) and
            value > 0
        )
    
    @staticmethod
    def is_valid_customer_id(value):
        """checks if customer ID is valid"""
        return (
            isinstance(value, int) and
            not isinstance(value, bool) and
            value > 0
        )
