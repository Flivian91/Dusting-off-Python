from models import ExpressDelivery, StandardDelivery

def main():
    express_delivery = ExpressDelivery("D001", "Mombasa", 500, 300)
    
    standard_delivery = StandardDelivery("D002", "Nairobi", 800, 3)
    
    print(express_delivery.calculate_cost())
    print(standard_delivery.calculate_cost())
    
    print(express_delivery.to_dict())
    print(standard_delivery.to_dict())
    
if __name__ == "__main__":
    main()