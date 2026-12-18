from model import PhysicalProduct, DigitalProduct

def main():
    
    laptop = PhysicalProduct(
    "P001", "Laptop", 85000, 500
    )

    ebook = DigitalProduct(
        "P002", "Python Guide", 1500, "PDF"
    )

    print(laptop.get_total_price())
    print(ebook.get_total_price())

    print(laptop.to_dict())
    print(ebook.to_dict())
    
if __name__ == "__main__":
    main()