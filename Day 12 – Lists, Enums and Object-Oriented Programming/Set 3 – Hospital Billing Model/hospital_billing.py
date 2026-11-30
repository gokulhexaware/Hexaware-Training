from abc import ABC, abstractmethod
from enum import Enum
class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"
class Patient:
    def __init__(self, patient_id, name, age):
        if not isinstance(patient_id, str) or not patient_id.strip():
            raise ValueError("Patient ID cannot be empty")
        self.__patient_id = patient_id
        self.name = name
        self.age = age
    @property
    def patient_id(self):
        return self.__patient_id
class Doctor:
    def __init__(self, doctor_id, name, department):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department
class Visit(ABC):
    def __init__(self, visit_id, patient, doctor, visit_type):
        self.visit_id = visit_id
        self.patient = patient
        self.doctor = doctor
        self.visit_type = visit_type
    @property
    def patient_id(self):
        return self.patient.patient_id
    @abstractmethod
    def calculate_bill(self):
        pass
class OutPatientVisit(Visit):
    def __init__(self, visit_id, patient, doctor, consultation_fee, medicine_cost):
        super().__init__(visit_id, patient, doctor, VisitType.OUTPATIENT)
        self.consultation_fee = consultation_fee
        self.medicine_cost = medicine_cost
    def calculate_bill(self):
        return self.consultation_fee + self.medicine_cost
class InPatientVisit(Visit):
    def __init__(self, visit_id, patient, doctor, days, room_charge, doctor_fee):
        super().__init__(visit_id, patient, doctor, VisitType.INPATIENT)
        self.days = days
        self.room_charge = room_charge
        self.doctor_fee = doctor_fee
    def calculate_bill(self):
        return (self.days * self.room_charge) + self.doctor_fee
class EmergencyVisit(Visit):
    def __init__(self, visit_id, patient, doctor, treatment_charge, surcharge):
        super().__init__(visit_id, patient, doctor, VisitType.EMERGENCY)
        self.treatment_charge = treatment_charge
        self.surcharge = surcharge
    def calculate_bill(self):
        return self.treatment_charge + self.surcharge
patients = [
    Patient("P101", "Arun", 35),
    Patient("P102", "Priya", 42),
    Patient("P103", "Kumar", 28),
    Patient("P104", "Divya", 30)
]
doctors = [
    Doctor("D101", "Dr. Ravi", "Cardiology"),
    Doctor("D102", "Dr. Meena", "Neurology"),
    Doctor("D103", "Dr. Kumar", "Emergency"),
    Doctor("D104", "Dr. Priya", "Cardiology")
]
visits = [
    OutPatientVisit("V101", patients[0], doctors[0], 500, 300),
    InPatientVisit("V102", patients[1], doctors[1], 3, 4000, 1500),
    EmergencyVisit("V103", patients[2], doctors[2], 2000, 1000),
    OutPatientVisit("V104", patients[3], doctors[3], 600, 200)
]
print("HOSPITAL BILLING REPORT")
print("=" * 60)
for visit in visits:
    print("Visit ID:", visit.visit_id)
    print("Patient ID:", visit.patient_id)
    print("Visit Type:", visit.visit_type.value)
    print("Doctor:", visit.doctor.name)
    print("Department:", visit.doctor.department)
    print("Total Bill: Rs.", visit.calculate_bill())
    print("-" * 60)
total_bill = sum(visit.calculate_bill() for visit in visits)
print("TOTAL HOSPITAL BILL: Rs.", total_bill)
monthly_totals = [
    [10000, 12000, 15000],
    [8000, 9000, 11000],
    [5000, 7000, 6000]
]
departments = ["Cardiology", "Neurology", "Emergency"]
months = ["January", "February", "March"]
print("\nDEPARTMENT-WISE MONTHLY COLLECTION")
print("=" * 60)
for i in range(len(departments)):
    print(departments[i], "Total: Rs.", sum(monthly_totals[i]))
print("\nMONTH-WISE COLLECTION")
print("-" * 60)
for j in range(len(months)):
    total = sum(monthly_totals[i][j] for i in range(len(departments)))
    print(months[j], ": Rs.", total)
grand_total = sum(sum(row) for row in monthly_totals)
print("-" * 60)
print("TOTAL MONTHLY COLLECTION: Rs.", grand_total)
