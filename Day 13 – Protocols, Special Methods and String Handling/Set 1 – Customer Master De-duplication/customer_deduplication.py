from dataclasses import dataclass, FrozenInstanceError
from typing import NamedTuple, Protocol
import sys
import csv
class Customer:
    def __init__(self, name, email, phone=""):
        self.name = name.strip()
        self.email = email.strip().lower()
        self.phone = phone.strip()
    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email
    def __hash__(self):
        return hash(self.email)
    def __repr__(self):
        return f"Customer(name={self.name!r}, email={self.email!r})"
    def __str__(self):
        return f"{self.name} - {self.email}"
    @classmethod
    def from_csv_line(cls, line):
        name, email, phone = next(csv.reader([line]))
        return cls(name, email, phone)
    @staticmethod
    def validate_email(email):
        email = email.strip()
        return "@" in email and "." in email.split("@")[-1]
@dataclass(frozen=True)
class CustomerData:
    name: str
    email: str
    phone: str = ""
    def __post_init__(self):
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "email", self.email.strip().lower())
        object.__setattr__(self, "phone", self.phone.strip())
class CustomerTuple(NamedTuple):
    name: str
    email: str
    phone: str = ""
class Notifier(Protocol):
    def send(self, message: str) -> None:
        ...
class EmailNotifier:
    def send(self, message):
        print("Email notification:", message)
class SmsNotifier:
    def send(self, message):
        print("SMS notification:", message)
def clean_name(name):
    return name.strip().title()
def split_name(full_name):
    parts = clean_name(full_name).split()
    first_name = parts[0] if parts else ""
    last_name = " ".join(parts[1:]) if len(parts) > 1 else ""
    return first_name, last_name
def mask_phone(phone):
    digits = "".join(char for char in phone if char.isdigit())
    if len(digits) <= 4:
        return "*" * len(digits)
    return "*" * (len(digits) - 4) + digits[-4:]
print("CUSTOMER MASTER DE-DUPLICATION")
print("\n1. CUSTOMER DUPLICATE REMOVAL")
customers = [
    Customer("Asha Kumar", "ASHA@gmail.com", "9876543210"),
    Customer("Rahul Raj", "rahul@gmail.com", "9876543211"),
    Customer("Asha K", "asha@gmail.com", "9876543212"),
    Customer("Priya S", "priya@gmail.com", "9876543213"),
    Customer("Rahul R", "RAHUL@gmail.com", "9876543214")
]
unique_customers = sorted(set(customers), key=lambda customer: customer.email)
print("Total records:", len(customers))
print("Unique customers:", len(unique_customers))
for customer in unique_customers:
    print(customer)
print("String representation:", str(customers[0]))
print("Object representation:", repr(customers[0]))
print("\n2. DATACLASS AND NAMEDTUPLE")
data_customer = CustomerData("Asha Kumar", "ASHA@gmail.com", "9876543210")
tuple_customer = CustomerTuple("Asha Kumar", "asha@gmail.com", "9876543210")
print("Frozen dataclass:", data_customer)
print("NamedTuple:", tuple_customer)
dataclass_memory = sys.getsizeof(data_customer) + sys.getsizeof(data_customer.__dict__)
tuple_memory = sys.getsizeof(tuple_customer)
print("Dataclass approximate object and dictionary size:", dataclass_memory, "bytes")
print("NamedTuple object size:", tuple_memory, "bytes")
try:
    data_customer.name = "New Name"
except FrozenInstanceError:
    print("Frozen dataclass cannot be modified")
try:
    tuple_customer.name = "New Name"
except AttributeError:
    print("NamedTuple cannot be modified")
print("Dataclass default phone:", CustomerData("Kiran", "kiran@gmail.com").phone)
print("NamedTuple default phone:", CustomerTuple("Kiran", "kiran@gmail.com").phone)
print("\n3. STRING HANDLING")
raw_name = "  asha kumar  "
cleaned_name = clean_name(raw_name)
first, last = split_name(raw_name)
print("Original name:", repr(raw_name))
print("Cleaned name:", cleaned_name)
print("First name:", first)
print("Last name:", last)
print("Masked phone:", mask_phone("9876543210"))
print("Original string ID:", id(raw_name))
print("Cleaned string ID:", id(cleaned_name))
print("Original string remains unchanged:", repr(raw_name))
text1 = sys.intern("customer@example.com")
text2 = sys.intern("customer@example.com")
print("Interned strings have same ID:", id(text1) == id(text2))
print("\n4. PROTOCOL AND NOTIFIERS")
notifiers = [EmailNotifier(), SmsNotifier()]
for notifier in notifiers:
    notifier.send("Customer registration completed")
print("\n5. CLASSMETHOD AND STATICMETHOD")
customer = Customer.from_csv_line("Vijay Kumar,vijay@gmail.com,9876501234")
print("Created from CSV:", customer)
print("Valid email:", Customer.validate_email("vijay@gmail.com"))
print("Invalid email:", Customer.validate_email("vijaygmail.com"))
print("\nDUPLICATE REMOVAL COMPLETED")
