class ExpenseRequest:
    # class attribute
    currency = "KES"
    
    def __init__(self, request_id, employee_id, description, amount):
        
        self.__status = "draft"
        self._reviewer_id = None
        self._rejection_reason = None
        
        if not isinstance(request_id, str):
            raise TypeError("Request ID must be a string.")
        
        if not request_id.strip():
            raise KeyError("Request ID cannot be empty.")
        
        self._request_id = request_id.strip()
        
        if not isinstance(employee_id, str):
            raise TypeError("Employee ID must be a string.")
        
        if not employee_id.strip():
            raise KeyError("Employee ID cannot be empty.")
        
        if not self._is_valid_amount(amount):
            raise ValueError("Amount must be positive integer")
        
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
    def reviewer_id(self):
        return self._reviewer_id

    @property
    def is_finalized(self):
        return True
    
    @property
    def rejection_reason(self):
        return self._rejection_reason
        
    @property
    def description(self):
        return self._description
    
    @description.setter
    def description(self, value):
        if not isinstance(value, str):
            raise TypeError("Description must be a string.")
        
        if not value.strip():
            raise KeyError("Description cannot be empty.")
        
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
        
        if self.status != "draft":
            raise ValueError("You can only edit amount on draft mode.")
        
        
        self._amount = value
        
    # INSTANCE METHODS
    def submit(self):
        if self.__status != "draft":
            raise ValueError(f"Cannot submit from {self.__status}.")
        
        self.__status = "submitted"
        
    def approve(self, reviewer_id):
        if not isinstance(reviewer_id, str):
            raise TypeError("Reviewer ID must be a string.")
        
        if not reviewer_id.strip():
            raise KeyError("Reviewer ID cannot be empty.")
        
        if reviewer_id == self.employee_id:
            raise ValueError("An employee cannot review their own request.")
        
        self._reviewer_id = reviewer_id.strip()
        
        if self.status != "submitted":
            raise ValueError(f"Cannot submit from {self.status}.")
        
        self.__status = "approved"
        self.is_finalized  
        
    def reject(self, reviewer_id, reason):
        if not isinstance(reviewer_id, str):
            raise TypeError("Reviewer ID must be a string.") 
        
        if not reviewer_id.strip():
            raise KeyError("Reviewer ID cannot be empty.")
        
        if reviewer_id == self.employee_id:
            raise ValueError("an employee cannot review their own request.")
        
        self._reviewer_id = reviewer_id.strip()
        
        if not isinstance(reason, str):
            raise TypeError("Rejected reason must be a string.")
        
        if not reason.strip():
            raise KeyError("Rejected reason cannot be empty.")
        
        self._rejection_reason = reason.strip()
        
        if self.status != "submitted":
            raise ValueError(f"Cannot submit from {self.status}.")
        
        self.__status = "rejected"
        self.is_finalized
        
        
    # Serialize data
    def to_dict(self):
        return {
            "request_id": self.request_id,
            "employee_id": self.employee_id,
            "description": self.description,
            "amount": self.amount,
            "status": self.status
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["request_id"],
            data["employee_id"],
            data["description"],
            data["amount"]
        )
    
    @staticmethod
    def _is_valid_amount(value):
        return (
            type(value) is int and 
            value > 0
        )

expense_records = {
    "request_id": "R01",
    "employee_id": "E01",
    "description": "I love coding",
    "amount": 3000
}
expense = ExpenseRequest.from_dict(expense_records)
expense.submit()
# expense.approve("R01")
expense.reject("R01", "i love")
expense.amount = 300

print(expense.to_dict())