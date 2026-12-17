from models import Developer, Employee, Manager, SupportEngineer


def main():
    developer = Developer("EMP001", "James", 70000)
    
    manager = Manager("EMP002", "Sarah", 100000)
    
    support_engineer = SupportEngineer("EMP003", "Alex", 45000)
    
    print("EMPLOYEE BENIFITS MANAGEMENT SYSTEM\n")
    
    # Developer summary
    print(f"Employee: {developer.name}")
    print(f"Annual Salary: KSH {developer.get_annual_salary():,}")
    print(f"Annual Training Allowance: KSH {developer.get_training_allowance():,}")
    print(f"Monthly Technical Allowance: KSH {developer.get_technical_allowance():,}\n")
    
    # Manager Summary
    print(f"Employee: {manager.name}")
    print(f"Annual Salary: KSH {manager.get_annual_salary():,}")
    print(f"Annual Bonus: KSH {manager.get_annual_bonus():,}")
    print(f"Monthly Management Allowance: KSH {manager.get_management_allowance():,}\n")
    
    
    # Support enginerr summary
    print(f"Employee: {support_engineer.name}")
    print(f"Annual Salary: KES {support_engineer.get_annual_salary():,}")
    print(f"Monthly Tansport Allowance: KES {support_engineer.get_transport_allowance():,}")
    print(f"Monthly Communication Allowance: KES {support_engineer.get_communication_allowance():,}\n")
    
    
if __name__ == "__main__":
    main()