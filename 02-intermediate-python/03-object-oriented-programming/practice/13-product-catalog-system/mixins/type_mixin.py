class TypeMixin:
    def to_dict(self):
        data = super().to_dict()
        
        data["product_type"] = type(self).__name__
        
        return data