from models import Manager, Developer

def main():
    manager = Manager("EMP01", "Flivian", 3000)
    developer = Developer("EMP02", "Alex", 400)
    print(manager.annual_leave_days)
    print(manager.calculate_annual_bonus())
if __name__ == "__main__":
    main()