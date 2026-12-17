from models import Employee

def main():
    employee = Employee("E01", "Flivian", 300)
    
    print(employee.monthly_salary)
    
if __name__ == "__main__":
    main()