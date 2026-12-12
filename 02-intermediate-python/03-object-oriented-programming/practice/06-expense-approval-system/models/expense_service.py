class ExpenseRequest:
    # class attribute
    currency = "KES"
    
    def __init__(self, request_id, employee_id, description, amount):
        
        self.__status = "draft"
        if not isinstance(request_id, str):
            raise TypeError("Request ID must be a string.")
        
        if not request_id.strip():
            raise ValueError("Request ID cannot be empty.")
        
        self._request_id = request_id.strip()
        
        if not isinstance(employee_id, str):
            raise TypeError("Employee ID must be a string.")
        
        if not employee_id.strip():
            raise ValueError("Employee ID cannot be empty.")
        self._employee_id = employee_id.strip()
        self.description = description
        self.amount = amount
    
    @property
    def request_id(self):
        return self._request_id
    
    @property
    def employee_id(self):
        return self._employee_id
    
    @property
    def status(self):
        return self.__status
        
    @property
    def description(self):
        return self._description
    
    @description.setter
    def description(self, value):
        if not isinstance(value, str):
            raise TypeError("Description must be a string.")
        
        if not value.strip():
            raise ValueError("Description cannot be empty.")
        
        if self.__status != "draft":
            raise ValueError("You can only edit description on draft mode.")
        
        self._description = value.strip()
    
    @property
    def amount(self):
        return self._amount
    
    @amount.setter
    def amount(self, value):
        if type(value) is not int:
            raise TypeError("Amount must be an integer.")
        
        if value < 0 :
            raise ValueError("Amount must be positive.")
        
        if self.__status != "draft":
            raise ValueError("You can only edit amount on draft mode.")
        
        self._amount = value

expense = ExpenseRequest("R02", "E02", "my best request", 200)
expense.amount = 400
print(expense.amount)