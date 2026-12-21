
from discounts.discount_rules import early_bird, sibling, scholarship, apply_discounts
from services.fee_service import Student
from transformations.fee_transformations import compare_results
from utils.closure_examples import demonstrate_closures
students = [
    Student("Arun", 25000),
    Student("Bala", 18000),
    Student("Kavin", 30000),
    Student("Ravi", 22000)
]
print("FEE AND DISCOUNT ENGINE")
original_fee = 10000
print("\nDISCOUNT CALCULATION")
print("Original Fee:", original_fee)
rules = [early_bird, sibling, scholarship]
current_fee = original_fee
for rule in rules:
    current_fee = rule(current_fee)
    print(f"{rule.name} Discount ({rule.percentage}%): Rs.{current_fee}")
final_fee = apply_discounts(original_fee, rules)
print("Final Payable Fee:", final_fee)
print("\nSTUDENT DETAILS SORTED BY FEE")
sorted_students = sorted(students, key=lambda student: student.get_fee())
for student in sorted_students:
    print(student.display())
print("\nBOUND METHODS WITH MAP")
fee_methods = [student.get_fee for student in students]
print(list(map(lambda method: method(), fee_methods)))
print("\nCONSTRUCTOR REFERENCE WITH MAP")
names = ["Mani", "Suresh", "Vijay"]
fees = [20000, 24000, 28000]
new_students = list(map(Student, names, fees))
for student in new_students:
    print(student.display())
print("\nDICTIONARY DISPATCH")
student_actions = {
    "display": students[0].display,
    "get_fee": students[0].get_fee
}
print(student_actions["display"]())
print("Fee:", student_actions["get_fee"]())
print("\nPROCEDURAL AND REFACTORED COMPARISON")
fee_records = [
    {"name": "Arun", "fee": 25000, "attendance": 90, "scholarship": True},
    {"name": "Bala", "fee": 18000, "attendance": 80, "scholarship": False},
    {"name": "Kavin", "fee": 30000, "attendance": 60, "scholarship": True},
    {"name": "Ravi", "fee": 22000, "attendance": 85, "scholarship": True}
]
compare_results(fee_records)
print("\nCLOSURE LATE BINDING DEMONSTRATION")
demonstrate_closures()
