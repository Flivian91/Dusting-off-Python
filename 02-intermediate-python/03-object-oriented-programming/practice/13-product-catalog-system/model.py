class Product:
    pass

class PhysicalProduct(Product):
    pass

class FragileProduct(PhysicalProduct):
    pass

class DigitalProduct(Product):
    pass

class TrackedDigitalProduct(DigitalProduct):
    pass

class TypeTaxin(TrackedDigitalProduct):
    pass

class VersionMixin(TrackedDigitalProduct):
    pass