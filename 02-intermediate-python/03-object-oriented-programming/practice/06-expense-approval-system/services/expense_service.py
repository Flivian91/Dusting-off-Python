from models.expense_request import ExpenseRequest
class ExpenseService:
    available_status = frozenset({"draft", "submitted", "approved", "rejected"})
    
    def __init__(self):
        self._requests = {}
    
        
    def add_request(self, request):
        if not isinstance(request, ExpenseRequest):
            raise TypeError("Enter a valid expense request.")
        
        request_id = request._request_id
        
        if request_id in self._requests:
            raise ValueError("Request ID already exists.")
        
        self._requests[request_id] = request
    
    def get_request(self, request_id):
        if type(request_id) is not str:
            raise TypeError("Request ID must be a string.")
        
        normalized_request_id = request_id.strip()
        
        if not normalized_request_id:
            raise ValueError("Request ID cannot be empty.")
        
        if normalized_request_id not in self._requests:
            raise KeyError("Request ID does not exists.")

        return self._requests[normalized_request_id]
    
    def submit_request(self, request_id):
        request = self.get_request(request_id)
        
        request.submit()
        
    def approve_request(self, request_id, reviewer_id):
        request = self.get_request(request_id)
        
        request.approve(reviewer_id)
    
    def reject_request(self, request_id, reviewer_id, reason):
        request = self.get_request(request_id)
        
        request.reject(reviewer_id, reason)
    

    def get_by_status(self, status):
        if type(status) is not str:
            raise TypeError("Request Status must be a string.")
        
        normalized_status = status.strip()
        
        if normalized_status not in ExpenseService.available_status:
            raise ValueError("Status not found!!.")
        
        return [
            request for request in self._requests.values()
            if request.status == normalized_status
            ]
    
    def get_by_employee(self, employee_id):
        if type(employee_id) is not str:
            raise TypeError("Employee ID must be a string.")
        
        normalized_employee_id = employee_id.strip()
        if not normalized_employee_id:
            raise ValueError('Employee ID cannot be empty.')
        
        available_employee = {
            request.employee_id for request in self._requests.values()
            }
        
        if normalized_employee_id not in available_employee:
            raise ValueError("Employee ID does not exists.")
        
        return [
            request for request in self._requests.values()
            if request.employee_id == normalized_employee_id
        ]
    
    def get_sorted_requests(self, descending = False):
        if type(descending) is not bool:
            raise TypeError("Invalid sort order.")
        
        return  sorted(
                self._requests.values(), 
                key=lambda request: request.amount,
                reverse = descending 
            )
        
        
    def get_summary(self):
        total_requests = len(self._requests)
        
        draft_count = len([
            request for request in self._requests.values() 
            if request.status == "draft"
        ]
        )
        
        submitted_count = len([
            request for request in self._requests.values() 
            if request.status == "submitted"
        ]
        )
        
        
        approved_count = len ([
            request for request in self._requests.values()
            if request.status == "approved"
        ]
        )
        
        rejected_count = len([
            request for request in self._requests.values()
            if request.status == "rejected"
        ]
        )
        
        
        total_approved_amount= sum([
            request.amount for request in self._requests.values()
            if request.status == "approved"
        ])
        
        return {
            "total_requests": total_requests,
            "draft": draft_count,
            "submitted": submitted_count,
            "approved": approved_count,
            "rejected": rejected_count,
            "total_approved_amount": total_approved_amount
        }
        
        
        
        
        