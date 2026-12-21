
class Student:
    def __init__(self, name, fee):
        self.name = name
        self.fee = fee
    def get_fee(self):
        return self.fee
    def display(self):
        return f"{self.name}: Rs.{self.fee}"
def create_student(name, fee):
    return Student(name, fee)
def process_students():
    students = [
        Student("Arun", 25000),
        Student("Bala", 18000),
        Student("Kavin", 30000),
        Student("Ravi", 22000)
    ]
    sorted_students = sorted(students, key=Student.get_fee)
    print("STUDENTS SORTED BY FEE")
    for student in sorted_students:
        print(student.display())
    fees = list(map(Student.get_fee, students))
    print("\nSTUDENT FEES")
    print(fees)
    student_data = [
        ("Arun", 25000),
        ("Bala", 18000),
        ("Kavin", 30000),
        ("Ravi", 22000)
    ]
    created_students = list(map(lambda data: Student(*data), student_data))
    print("\nCONSTRUCTOR REFERENCE")
    for student in created_students:
        print(student.display())
    actions = {
        "display": Student.display,
        "get_fee": Student.get_fee
    }
    print("\nDICTIONARY DISPATCH")
    print(actions["display"](students[0]))
    print("Fee:", actions["get_fee"](students[0]))
    return students
