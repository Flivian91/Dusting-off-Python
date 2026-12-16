from models.expense_request import ExpenseRequest
class ExpenseService:
    available_status = {"draft", "submitted", "approved", "rejected"}
    
    def __init__(self):
        self._requests = {}
    
    @property
    def requests(self):
        return self._requests
        
    def add_request(self, request):
        if not isinstance(request, ExpenseRequest):
            raise TypeError("Enter a valid expense request.")
        
        request_id = request.request_id
        
        if request_id in self.requests:
            raise ValueError("Request ID already exists.")
        
        self._requests[request_id] = request
    
    def get_request(self, request_id):
        id = request_id.strip()
        if not id:
            raise ValueError("Request Id cannot be empty.")
        
        if id not in self.requests:
            raise KeyError("Request ID does not exists.")

        return self._requests[id]
    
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
        if status.strip() not in ExpenseService.available_status:
            raise ValueError("Status not found!!.")
        
        return [
            request for request in self.requests.values()
            if request.status == status.strip()
            ]
    
    def get_by_employee(self, employee_id):
        if not employee_id.strip():
            raise ValueError('Employee ID cannot be empty.')
        
        available_employee = {
            request.employee_id for request in self.requests.values()
            }
        
        if employee_id.strip() not in available_employee:
            raise ValueError("Employee ID does not exists.")
        
        return [
            request.request_id for request in self.requests.values()
            if request.employee_id == employee_id.strip()
        ]
    
    def get_sorted_requests(self, descending = False):
        if type(descending) is not bool:
            raise TypeError("Invalid sort order.")
        
        return [
            request for request in sorted(
                self.requests.values(), 
                key=lambda request: request.amount,
                reverse = descending 
            )
        ]
        
    def get_summary(self):
        total_requests = len(self.requests)
        
        draft_count = len([
            request for request in self.requests.values() 
            if request.status == "draft"
        ]
        )
        
        submitted_count = len([
            request for request in self.requests.values() 
            if request.status == "submitted"
        ]
        )
        
        
        approved_count = len ([
            request for request in self.requests.values()
            if request.status == "approved"
        ]
        )
        
        rejected_count = len([
            request for request in self.requests.values()
            if request.status == "rejected"
        ]
        )
        
        
        total_approved_amount= sum([
            request.amount for request in self.requests.values()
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
        
        
        
        
        