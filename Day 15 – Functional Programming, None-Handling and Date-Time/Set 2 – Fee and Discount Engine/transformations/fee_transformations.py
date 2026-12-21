
def calculate_original_fees(students):
    result = []
    for student in students:
        if student["attendance"] >= 75:
            fee = student["fee"]
            if student["scholarship"]:
                fee = fee - fee * 0.20
            result.append({"name": student["name"], "payable": round(fee, 2)})
    return result
def calculate_refactored_fees(students):
    return list(map(lambda student: {"name": student["name"], "payable": round(student["fee"] * (0.8 if student["scholarship"] else 1), 2)}, filter(lambda student: student["attendance"] >= 75, students)))
def compare_results(students):
    original = calculate_original_fees(students)
    refactored = calculate_refactored_fees(students)
    print("ORIGINAL PROCEDURAL RESULT")
    for student in original:
        print(student)
    print("\nREFACTORED FUNCTIONAL RESULT")
    for student in refactored:
        print(student)
    print("\nBEHAVIOUR COMPARISON")
    print("Results are identical:", original == refactored)
    return original == refactored
