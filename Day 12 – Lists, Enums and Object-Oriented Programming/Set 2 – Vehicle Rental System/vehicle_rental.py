from abc import ABC, abstractmethod
from enum import Enum
class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"
class Vehicle(ABC):
    def __init__(self, registration_number, mileage, vehicle_type):
        self.registration_number = registration_number
        self.mileage = mileage
        self.vehicle_type = vehicle_type
    @property
    def registration_number(self):
        return self.__registration_number
    @registration_number.setter
    def registration_number(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Registration number cannot be empty")
        self.__registration_number = value
    @property
    def mileage(self):
        return self.__mileage
    @mileage.setter
    def mileage(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Mileage cannot be negative")
        self.__mileage = value
    @abstractmethod
    def daily_rate(self):
        pass
    @abstractmethod
    def late_fee(self, days):
        pass
class Car(Vehicle):
    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.CAR)
    def daily_rate(self):
        return 3000
    def late_fee(self, days):
        return days * 500
class Bike(Vehicle):
    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.BIKE)
    def daily_rate(self):
        return 800
    def late_fee(self, days):
        return days * 150
class Van(Vehicle):
    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.VAN)
    def daily_rate(self):
        return 5000
    def late_fee(self, days):
        return days * 800
class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name
class Rental:
    def __init__(self, rental_id, vehicle, customer, days, late_days=0):
        self.rental_id = rental_id
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days
    def calculate_amount(self):
        rent = self.vehicle.daily_rate() * self.days
        late_charge = self.vehicle.late_fee(self.late_days)
        return rent + late_charge
class BillingService:
    def calculate_total_revenue(self, rentals):
        total = 0
        for rental in rentals:
            total += rental.calculate_amount()
        return total
class RentalReport:
    def display_rentals(self, rentals):
        print("VEHICLE RENTAL REPORT")
        print("=" * 65)
        for rental in rentals:
            print("Rental ID:", rental.rental_id)
            print("Customer:", rental.customer.name)
            print("Vehicle Type:", rental.vehicle.vehicle_type.value)
            print("Registration Number:", rental.vehicle.registration_number)
            print("Mileage:", rental.vehicle.mileage, "km")
            print("Rental Days:", rental.days)
            print("Daily Rate: Rs.", rental.vehicle.daily_rate())
            print("Late Days:", rental.late_days)
            print("Late Fee: Rs.", rental.vehicle.late_fee(rental.late_days))
            print("Rental Amount: Rs.", rental.calculate_amount())
            print("-" * 65)
        billing = BillingService()
        print("TOTAL RENTAL REVENUE: Rs.", billing.calculate_total_revenue(rentals))
customers = [
    Customer("C101", "Arun"),
    Customer("C102", "Bala"),
    Customer("C103", "Priya"),
    Customer("C104", "Kumar")
]
rentals = [
    Rental("R101", Car("TN01AB1234", 25000), customers[0], 3, 1),
    Rental("R102", Bike("TN02CD5678", 12000), customers[1], 2, 0),
    Rental("R103", Van("TN03EF9012", 45000), customers[2], 4, 2),
    Rental("R104", Car("TN04GH3456", 30000), customers[3], 2, 1)
]
report = RentalReport()
report.display_rentals(rentals)
