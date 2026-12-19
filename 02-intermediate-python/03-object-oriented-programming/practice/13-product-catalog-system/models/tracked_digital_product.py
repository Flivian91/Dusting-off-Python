from mixins import TypeMixin, VersionMixin
from .digital_product import DigitalProduct

class TrackedDigitalProduct(TypeMixin, VersionMixin, DigitalProduct):
    pass