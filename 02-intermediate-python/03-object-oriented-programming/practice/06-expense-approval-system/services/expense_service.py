
class ExpenseService:
    
    def __init__(self):
        self._requests = []
    
    @property
    def requests(self):
        return self._requests
        
    def add_request(self, request):
        if not request:
            raise KeyError("No request submited")
        
        self._requests.append(request)