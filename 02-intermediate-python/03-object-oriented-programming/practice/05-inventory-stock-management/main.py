from models import InventoryItem

# Intialize main file
def main():
    item = InventoryItem("I001", "Keyboard", 2500, 10)
    
    item.restock(30)
    item.sell(20)
    
    print(item.stock)
    print(item.inventory_value)
    print(item.movement_history)
    
if __name__ == "__main__":
    main()