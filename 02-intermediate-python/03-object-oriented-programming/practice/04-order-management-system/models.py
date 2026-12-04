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