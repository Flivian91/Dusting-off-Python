class Product:
    def __int__(self, product_id, name, price, category):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")
        
        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")
        
        self.__product_id = product_id.strip()
        self.name = name
        self.price = price
        self.category = category
        self.__is_active = True
        
    @property
    def product_id(self):
        return self.__product_id
    
    @property
    def is_active(self):
        return self.__is_active
    
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string.")
        
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        
        self.__name = value.strip()
    
    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, value):
        if type(value) is not int:
            raise TypeError("Price must be an integer.")
        
        if value <= 0:
            raise ValueError("Price must be positivie.")
        
        self.__price = value
        
    @property
    def category(self):
        return self.__category
    
    @category.setter
    def category(self, value):
        if not isinstance(value, str):
            raise TypeError("Category must be a string.")
        
        if not value.strip():
            raise ValueError("Category cannot be empty.")
        
        self.__category = value
        