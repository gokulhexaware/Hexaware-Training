from abc import ABC, abstractmethod
from enum import Enum
class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"
class Policy(ABC):
    def __init__(self, policy_number, holder_name, status):
        self.policy_number = policy_number
        self.holder_name = holder_name
        self.status = status
    @property
    def policy_number(self):
        return self.__policy_number
    @policy_number.setter
    def policy_number(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Policy number cannot be empty")
        self.__policy_number = value
    @abstractmethod
    def calculate_premium(self):
        pass
class MotorPolicy(Policy):
    def __init__(self, policy_number, holder_name, vehicle_value, status):
        super().__init__(policy_number, holder_name, status)
        self.vehicle_value = vehicle_value
    def calculate_premium(self):
        return self.vehicle_value * 0.05
class HealthPolicy(Policy):
    def __init__(self, policy_number, holder_name, age, status):
        super().__init__(policy_number, holder_name, status)
        self.age = age
    def calculate_premium(self):
        return 5000 + self.age * 100
class TravelPolicy(Policy):
    def __init__(self, policy_number, holder_name, travel_days, status):
        super().__init__(policy_number, holder_name, status)
        self.travel_days = travel_days
    def calculate_premium(self):
        return self.travel_days * 200
class HomePolicy(Policy):
    def __init__(self, policy_number, holder_name, property_value, status):
        super().__init__(policy_number, holder_name, status)
        self.property_value = property_value
    def calculate_premium(self):
        return self.property_value * 0.02
policies = [
    MotorPolicy("M101", "Arun", 500000, PolicyStatus.ACTIVE),
    MotorPolicy("M102", "Bala", 600000, PolicyStatus.ACTIVE),
    HealthPolicy("H101", "Kumar", 30, PolicyStatus.ACTIVE),
    HealthPolicy("H102", "Priya", 40, PolicyStatus.DRAFT),
    TravelPolicy("T101", "Rahul", 10, PolicyStatus.ACTIVE),
    TravelPolicy("T102", "Divya", 15, PolicyStatus.LAPSED),
    MotorPolicy("M103", "Vijay", 400000, PolicyStatus.CANCELLED),
    HomePolicy("HM101", "Meena", 3000000, PolicyStatus.ACTIVE)
]
print("INSURANCE POLICY PREMIUM REPORT")
print("=" * 55)
for policy in policies:
    print("Policy Number:", policy.policy_number)
    print("Holder Name:", policy.holder_name)
    print("Status:", policy.status.value)
    print("Premium: Rs.", format(policy.calculate_premium(), ".2f"))
    print("-" * 55)
monthly_collections = [
    [10000, 12000, 15000, 13000],
    [8000, 9000, 11000, 10000],
    [15000, 14000, 16000, 18000]
]
regions = ["North", "South", "West"]
months = ["January", "February", "March", "April"]
print("\nMONTHLY PREMIUM COLLECTION")
print("=" * 55)
for i in range(len(regions)):
    print(regions[i], "Region Total: Rs.", sum(monthly_collections[i]))
print("\nMONTH-WISE COLLECTION TOTALS")
print("-" * 55)
for j in range(len(months)):
    total = sum(monthly_collections[i][j] for i in range(len(regions)))
    print(months[j] + ": Rs.", total)
grand_total = sum(sum(row) for row in monthly_collections)
print("-" * 55)
print("TOTAL COLLECTION: Rs.", grand_total)
print("\nPOLICY NUMBER VALIDATION")
try:
    MotorPolicy("", "Test User", 500000, PolicyStatus.ACTIVE)
except ValueError as error:
    print("Validation Test:", error)
