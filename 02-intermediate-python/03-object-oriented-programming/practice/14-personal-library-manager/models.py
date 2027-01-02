class Book:
    def __init__(self, 
                 title: str,
                 author: str
                 ):
        self.title = title
        self.author = author
        self.__is_read: bool = False
        
    @property
    def is_read(self) -> bool:
        return self.__is_read  
      
    @property
    def title(self) -> str:
        return self.__title
    
    @title.setter
    def title(self, value) -> None:
        if not isinstance(value, str):
            raise TypeError("Title must be a string.")
        
        normalized_title = value.strip()
        if not normalized_title:
            raise ValueError("Title cannot be empty.")
        
        self.__title = normalized_title
    
    @property
    def author(self) -> str:
        return self.__author
    
    @author.setter
    def author(self, value):
        if not isinstance(value, str):
            raise TypeError("Author must be a string.")
        
        normalized_author = value.strip()
        if not normalized_author:
            raise ValueError("Author cannot be empty.")
        
        self.__author = normalized_author
    
    def mark_as_read(self) -> None:
        self.__is_read = True
        
    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "is_read": self.__is_read
        }
    
    @classmethod
    def from_dict(cls, data:dict):
        return cls(
            data["title"],
            data["author"]
        )    