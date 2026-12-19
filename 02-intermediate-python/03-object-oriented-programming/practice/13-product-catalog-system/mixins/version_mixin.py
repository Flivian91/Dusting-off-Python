class VersionMixin:
    version = 1
    
    def to_dict(self):
        data = super().to_dict()
        
        data["version"] = self.version
        
        return data