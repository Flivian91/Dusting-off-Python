from models import Product

class CatalogService:
    def __init__(self):
        self.__products = {}
        
    @property
    def products(self):
        return self.__products
    
    def add_product(self, product):
        if not isinstance(product, Product):
            raise TypeError("Enter a valid Product object.")
        
        product_id = product.product_id
        
        if product_id in self.__products:
            raise ValueError("Product ID already exists.")
        
        self.__products[product_id] = product
    
    def get_product(self, product_id):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")
        
        normalized_product_id = product_id.strip()
        
        if not normalized_product_id:
            raise ValueError("Product ID cannot be empty.")
        
        if normalized_product_id not in self.__products:
            raise KeyError("Product ID does not exist.")
        
        return self.__products[product_id]
    
    def remove_product(self, product_id):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")
        
        normalized_product_id = product_id.strip()
        
        if not normalized_product_id:
            raise ValueError("Product ID cannot be empty.")
        
        if normalized_product_id not in self.__products:
            raise KeyError("Product ID doest not exist.")
        
        self.__products.pop(product_id)