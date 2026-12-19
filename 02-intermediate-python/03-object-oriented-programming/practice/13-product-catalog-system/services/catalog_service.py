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
    
