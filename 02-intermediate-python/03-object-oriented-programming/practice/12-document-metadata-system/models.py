class Document:
    
    def __init__(self, document_id, title):
        if not isinstance(document_id, str):
            raise TypeError("Document ID must be a string.")
        
        if not document_id.strip():
            raise ValueError("Document ID cannot be empty.")
        
        self.__document_id = document_id.strip()
        self.title = title
        
    @property
    def document_id(self):
        return self.__document_id
    
    @property
    def title(self):
        return self.__title
    
    @title.setter
    def title(self, value):
        if not isinstance(value, str):
            raise TypeError("Title must be a string.")
        
        if not value.strip():
            raise ValueError("Title cannot be empty.")
        
        self.__title = value.strip().lower()
        
    def to_dict(self):
        return {
            "document_id": self.document_id,
            "title": self.title
        }
class StatusMixin:
    status = "draft"
    
    def to_dict(self):
        data = super().to_dict()
        
        data["status"] = self.status

        return data
    
class VersionMixin:
    version = 1
    
    def to_dict(self):
        data = super().to_dict()
        
        data["version"] = self.version
        
        return data

class Report(StatusMixin, VersionMixin, Document):
    pass