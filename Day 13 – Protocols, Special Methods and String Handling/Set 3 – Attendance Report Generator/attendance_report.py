from dataclasses import dataclass, FrozenInstanceError
from datetime import datetime
class Learner:
    def __init__(self, learner_id, name):
        self.learner_id = learner_id.strip().upper()
        self.name = name.strip()
    def __eq__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.learner_id == other.learner_id
    def __hash__(self):
        return hash(self.learner_id)
    def __str__(self):
        return f"{self.learner_id} - {self.name}"
    def __repr__(self):
        return f"Learner(learner_id={self.learner_id!r}, name={self.name!r})"
    @staticmethod
    def validate_learner_id(learner_id):
        learner_id = learner_id.strip().upper()
        return learner_id.startswith("L") and learner_id[1:].isdigit() and len(learner_id) == 4
    @classmethod
    def from_dictionary(cls, data):
        return cls(data["learner_id"], data["name"])
class Course:
    def __init__(self, course_id, course_name):
        self.course_id = course_id.strip().upper()
        self.course_name = course_name.strip()
    def __eq__(self, other):
        if not isinstance(other, Course):
            return NotImplemented
        return self.course_id == other.course_id
    def __hash__(self):
        return hash(self.course_id)
    def __str__(self):
        return f"{self.course_id} - {self.course_name}"
    def __repr__(self):
        return f"Course(course_id={self.course_id!r}, course_name={self.course_name!r})"
@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    attendance_date: str
    status: str
def parse_attendance_line(line):
    parts = [part.strip() for part in line.split("|")]
    if len(parts) != 4:
        raise ValueError("Incorrect number of fields")
    learner_id, name, attendance_date, status = parts
    if not Learner.validate_learner_id(learner_id):
        raise ValueError("Invalid learner ID")
    if not name:
        raise ValueError("Learner name cannot be empty")
    try:
        datetime.strptime(attendance_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format")
    if status not in ("P", "A"):
        raise ValueError("Status must be P or A")
    return AttendanceRecord(learner_id.upper(), name, attendance_date, status)
def generate_report(records):
    title = "ATTENDANCE REPORT"
    print(title.center(65, "="))
    print("Learner ID".ljust(15), "Learner Name".ljust(20), "Date".ljust(15), "Status".rjust(8))
    print("-" * 65)
    present = 0
    absent = 0
    for record in records:
        status_text = "Present" if record.status == "P" else "Absent"
        print(
            record.learner_id.ljust(15),
            record.learner_name.ljust(20),
            record.attendance_date.ljust(15),
            status_text.rjust(8)
        )
        if record.status == "P":
            present += 1
        else:
            absent += 1
    total = len(records)
    percentage = (present / total * 100) if total else 0
    print("-" * 65)
    print("Total Records:", format(total, "d"))
    print("Present:", format(present, "d"))
    print("Absent:", format(absent, "d"))
    print("Attendance Percentage:", format(percentage, ".2f") + "%")
print("ATTENDANCE REPORT GENERATOR")
print("\n1. LEARNER AND COURSE DICTIONARY KEYS")
learner1 = Learner("L101", "Asha")
learner2 = Learner("L102", "Rahul")
learner3 = Learner("L101", "Asha Kumar")
course1 = Course("C101", "Python Programming")
course2 = Course("C102", "Database Management")
course3 = Course("C101", "Python Training")
learner_attendance = {
    learner1: "Present",
    learner2: "Absent",
    learner3: "Present"
}
course_details = {
    course1: "Completed",
    course2: "In Progress",
    course3: "Completed"
}
print("Learner dictionary:")
for learner, status in learner_attendance.items():
    print(learner, ":", status)
print("Learner dictionary size:", len(learner_attendance))
print("Course dictionary:")
for course, status in course_details.items():
    print(course, ":", status)
print("Course dictionary size:", len(course_details))
print("\n2. ATTENDANCE REPORT")
attendance_records = [
    AttendanceRecord("L101", "Asha", "2024-03-01", "P"),
    AttendanceRecord("L102", "Rahul", "2024-03-01", "A"),
    AttendanceRecord("L103", "Priya", "2024-03-01", "P"),
    AttendanceRecord("L104", "Vijay", "2024-03-01", "P"),
    AttendanceRecord("L105", "Kiran", "2024-03-01", "A")
]
generate_report(attendance_records)
print("\n3. ATTENDANCE LINE VALIDATION")
attendance_lines = [
    "L101|Asha|2024-03-01|P",
    "L102|Rahul|2024-03-01|A",
    "L103|Priya|2024-03-02|P",
    "L106|Vijay|2024-03-01|X",
    "L107|Kiran|01-03-2024|P",
    "L108|Meena|2024-03-01",
    "Invalid|Arun|2024-03-01|P"
]
valid_records = []
for line in attendance_lines:
    try:
        record = parse_attendance_line(line)
        valid_records.append(record)
        print("Valid:", record)
    except ValueError as error:
        print("Malformed:", line, "-", error)
print("\n4. FROZEN ATTENDANCE RECORD")
record = AttendanceRecord("L101", "Asha", "2024-03-01", "P")
print("Attendance record:", record)
try:
    record.status = "A"
except FrozenInstanceError:
    print("AttendanceRecord is immutable and cannot be modified")
print("\n5. STATICMETHOD AND CLASSMETHOD")
print("Valid learner ID:", Learner.validate_learner_id("L101"))
print("Invalid learner ID:", Learner.validate_learner_id("ABC"))
learner_data = {"learner_id": "L109", "name": "Meena"}
new_learner = Learner.from_dictionary(learner_data)
print("Learner created from dictionary:", new_learner)
print("\nATTENDANCE REPORT GENERATION COMPLETED")
