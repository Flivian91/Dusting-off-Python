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
            raise KeyError("Product ID does not exist.")
        
        self.__products.pop(product_id)
    
    def activate_product(self, product_id):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")
        
        normalized_product_id = product_id.strip()
        
        if not normalized_product_id:
            raise ValueError("Product ID cannot be empty.")
        
        if normalized_product_id not in self.__products:
            raise KeyError("Product ID does not exist.")
        
        product = self.get_product(normalized_product_id)
        
        product.activate()
        
    def deactivate_product(self, product_id):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")
        
        normalized_product_id = product_id.strip()
        
        if not normalized_product_id:
            raise ValueError("Product ID cannot be empty.")
        
        if normalized_product_id not in self.__products:
            raise KeyError("Product ID does not exists.")
        
        product = self.get_product(normalized_product_id)
        
        product.deactivate()
    
    def get_all_products(self):
        return [
            product for product in self.__products.values()
        ]
    
    def get_active_products(self):
        return [
            product for product in self.__products.values()
            if product.is_active
        ]
        
    def get_by_category(self, category):
        if not isinstance(category, str):
            raise TypeError("Category must be a string.")
        
        normalized_category = category.strip().lower()
        
        if not normalized_category:
            raise ValueError("Category cannot be empty.")
        
        available_categories = {
            product.category for product in self.get_all_products()
            }
        
        if normalized_category not in available_categories:
            raise KeyError("Category does not exists.")
        
        products = [
            product for product in self.__products.values()
            if product.category == category
        ]
        
        return products
    
    def get_sorted_products(self, reversed=False):
        if reversed not in (True, False):
            raise ValueError("Reverse order must be Tru or False.")
        
        sorted_products = [
            product for product in
            sorted(
                self.__products.values(), 
                key=lambda product: product.get_total_price(),
                reverse=reversed
                )
        ]
        return sorted_products
    
    def export_catalog(self):
        return [
            product.to_dict() for product in self.__products.values()
        ]
    
    def get_summary(self):
        total_products = len(self.get_all_products())
        active_products = len(self.get_active_products())
        total_catalog_price = sum(
            product.get_total_price() for product in self.__products.values()
            )
        average_price = total_catalog_price / total_products
        
        return {
            "total_products": total_products,
            "active_products": active_products,
            "total_catalog_price": total_catalog_price,
            "average_price": average_price
        }
        
        
        