from models.expense_request import ExpenseRequest
from services.expense_service import ExpenseService


def main():
    expense_records = {
        "request_id": "R01",
        "employee_id": "E01",
        "description": "I love coding",
        "amount": 3000
    }
    expense = ExpenseRequest.from_dict(expense_records)

    service = ExpenseService()

    print(expense.amount)
    print(service._requests)

if __name__ == "__main__":
    main()