from collections import deque
from functools import total_ordering
from typing import Generic, TypeVar
from dataclasses import dataclass
T = TypeVar("T")
class Repository(Generic[T]):
    def __init__(self):
        self.items = {}
    def add(self, key, item):
        if key in self.items:
            raise ValueError(f"{key} already exists")
        self.items[key] = item
    def get(self, key):
        return self.items.get(key)
    def remove(self, key):
        return self.items.pop(key, None)
    def all(self):
        return list(self.items.values())
@total_ordering
class Product:
    def __init__(self, sku, name, category, quantity):
        self.sku = sku
        self.name = name
        self.category = category
        self.quantity = quantity
    def sort_key(self):
        return (self.category, -self.quantity, self.name.lower(), self.sku)
    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sort_key() == other.sort_key()
    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sort_key() < other.sort_key()
    def __str__(self):
        return f"{self.sku} | {self.name} | {self.category} | Stock: {self.quantity}"
@dataclass
class Supplier:
    supplier_id: str
    name: str
    contact: str
class InventoryManager:
    def __init__(self):
        self.inventory = {}
        self.activity_log = deque(maxlen=10)
    def record_activity(self, message):
        self.activity_log.append(message)
    def add_product(self, product):
        if product.sku in self.inventory:
            print(f"Product {product.sku} already exists")
            return
        self.inventory[product.sku] = product
        self.record_activity(f"Added {product.name}: {product.quantity} units")
    def update_stock(self, sku, quantity):
        if sku not in self.inventory:
            print(f"Product {sku} not found")
            return
        old_quantity = self.inventory[sku].quantity
        self.inventory[sku].quantity = quantity
        self.record_activity(f"Updated {self.inventory[sku].name}: {old_quantity} to {quantity}")
    def remove_product(self, sku):
        product = self.inventory.pop(sku, None)
        if product is None:
            print(f"Product {sku} not found")
            return
        self.record_activity(f"Removed {product.name} from inventory")
    def low_stock(self, limit=10):
        return [product for product in self.inventory.values() if product.quantity < limit]
    def sorted_products(self):
        return sorted(self.inventory.values(), key=lambda product: (product.category, -product.quantity, product.name.lower()))
    def show_inventory(self):
        for product in self.inventory.values():
            print(product)
products = [
    Product("P001", "Laptop", "Electronics", 15),
    Product("P002", "Mouse", "Accessories", 8),
    Product("P003", "Keyboard", "Accessories", 12),
    Product("P004", "Monitor", "Electronics", 5),
    Product("P005", "USB Cable", "Accessories", 25),
    Product("P006", "Headset", "Electronics", 9),
    Product("P007", "Webcam", "Electronics", 7),
    Product("P008", "Docking Station", "Accessories", 4)
]
manager = InventoryManager()
print("=" * 65)
print("RETAIL INVENTORY MANAGEMENT SYSTEM")
print("=" * 65)
print("\nSTEP 1: INITIAL INVENTORY")
for product in products:
    manager.add_product(product)
manager.show_inventory()
print("\nADDING A NEW PRODUCT")
manager.add_product(Product("P009", "HDMI Cable", "Accessories", 6))
print("\nUPDATING STOCK")
manager.update_stock("P003", 6)
manager.update_stock("P005", 18)
print("\nREMOVING A PRODUCT")
manager.remove_product("P002")
print("\nCURRENT INVENTORY")
manager.show_inventory()
print("\nSTEP 2: LOW STOCK PRODUCTS")
for product in sorted(manager.low_stock()):
    print(product)
print("\nSTEP 3: PRODUCTS SORTED BY CATEGORY, STOCK AND NAME")
for product in manager.sorted_products():
    print(product)
print("\nTOTAL_ORDERING COMPARISON")
comparison_products = sorted(manager.inventory.values())
for product in comparison_products:
    print(product)
print("\nSTEP 4: RECENT STOCK MOVEMENTS")
for movement in manager.activity_log:
    print(movement)
print(f"Recent movements stored: {len(manager.activity_log)}")
print("\nSTEP 5: GENERIC REPOSITORY FOR PRODUCTS")
product_repository = Repository[Product]()
for product in manager.inventory.values():
    product_repository.add(product.sku, product)
for product in product_repository.all():
    print(product)
print("\nSEARCHING FOR A PRODUCT")
found_product = product_repository.get("P003")
print(found_product if found_product else "Product not found")
print("\nSTEP 6: GENERIC REPOSITORY FOR SUPPLIERS")
supplier_repository = Repository[Supplier]()
suppliers = [
    Supplier("S001", "ABC Distributors", "9876543210"),
    Supplier("S002", "Tech World", "9876501234"),
    Supplier("S003", "Global Electronics", "9876512345")
]
for supplier in suppliers:
    supplier_repository.add(supplier.supplier_id, supplier)
for supplier in supplier_repository.all():
    print(f"{supplier.supplier_id} | {supplier.name} | {supplier.contact}")
print("\nSTEP 7: INTEGER CACHING AND IDENTITY")
small_number_1 = int("100")
small_number_2 = int("100")
large_number_1 = int("1000")
large_number_2 = int("1000")
print(f"Small integer values equal: {small_number_1 == small_number_2}")
print(f"Small integer objects identical: {small_number_1 is small_number_2}")
print(f"Large integer values equal: {large_number_1 == large_number_2}")
print(f"Large integer objects identical: {large_number_1 is large_number_2}")
print("\nINVENTORY MANAGEMENT COMPLETED")
