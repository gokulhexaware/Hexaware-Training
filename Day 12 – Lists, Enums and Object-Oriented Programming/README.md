Day 12 – Python Object-Oriented Programming

This repository contains all three sets of the Day 12 Python assignment completed as part of Hexaware Training.

The assignment focuses on applying object-oriented programming concepts through practical examples. Each set is implemented using Python classes, objects, inheritance, encapsulation, polymorphism, abstraction, enums, and composition.

Set 1 – Insurance Policy Hierarchy

Implemented an Insurance Policy Management System using an abstract Policy class and different policy types.

Concepts covered:
- Abstract classes and methods
- Inheritance
- Method overriding and polymorphism
- Encapsulation using private attributes and properties
- Enum for policy status
- Lists and nested lists
- Premium calculation and collection reports
- Open/Closed Principle

A new HomePolicy class is added without changing the existing policy classes.

Set 2 – Vehicle Rental System

Implemented a Vehicle Rental System to calculate rental charges and total revenue for different vehicle types.

Concepts covered:
- Abstract classes and methods
- Inheritance and polymorphism
- Encapsulation using private attributes and properties
- Enum for vehicle types
- Composition using Rental, Vehicle, and Customer
- Separate classes for billing and reporting
- Rental amount and revenue calculation
- Single Responsibility Principle

The system handles cars, bikes, and vans with different daily rates and late fees.

Set 3 – Hospital Billing Model

Implemented a Hospital Billing System to calculate bills for different types of patient visits.

Concepts covered:
- Abstract classes and methods
- Inheritance and polymorphism
- Encapsulation using a read-only patient identifier
- Enum for visit types
- Composition using Patient, Doctor, and Visit
- Lists and nested lists
- Department-wise and monthly collection reports

The system supports outpatient, inpatient, and emergency visits with different billing calculations.

Project Structure

Day_12/
│
├── Set_1_Insurance_Policy/
│   ├── insurance_policy.py
│   ├── class_diagram.png
│   ├── README.md
│   └── Screenshots/
│
├── Set_2_Vehicle_Rental/
│   ├── vehicle_rental.py
│   ├── class_diagram.png
│   ├── README.md
│   └── Screenshots/
│
└── Set_3_Hospital_Billing/
    ├── hospital_billing.py
    ├── class_diagram.png
    ├── README.md
    └── Screenshots/

Technologies Used

- Python
- Object-Oriented Programming
- Python Enum
- Abstract Base Classes
- Draw.io for class diagrams

How to Run

Run each Python file separately from its respective folder.

For Set 1:

python insurance_policy.py

For Set 2:

python vehicle_rental.py

For Set 3:

python hospital_billing.py

Assignment Deliverables

Each set includes:
- Complete Python source code
- UML class diagram
- README documentation
- Screenshots of program execution
Learning Outcome

Through these three sets, I practised implementing object-oriented programming concepts in real-world scenarios. I also learned how to structure classes, apply inheritance and composition, protect data using encapsulation, and use polymorphism to handle different operations through a common interface.

Completed as part of Hexaware Python Training.