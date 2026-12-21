
def create_late_binding_functions():
    functions = []
    for percentage in [10, 20, 30]:
        functions.append(lambda amount: amount * percentage / 100)
    return functions
def create_fixed_functions():
    functions = []
    for percentage in [10, 20, 30]:
        functions.append(lambda amount, rate=percentage: amount * rate / 100)
    return functions
def demonstrate_closures():
    late_functions = create_late_binding_functions()
    fixed_functions = create_fixed_functions()
    print("LATE BINDING RESULT")
    for function in late_functions:
        print(function(1000))
    print("\nFIXED CLOSURE RESULT")
    for function in fixed_functions:
        print(function(1000))
