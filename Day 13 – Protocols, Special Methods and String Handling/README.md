Python Track – Day 13
Protocols, Special Methods and String Handling

This repository contains my Day 13 Python assignments completed as part of the Hexaware Python Training Program.

The assignment focuses on Python concepts such as Protocols, Class Methods, Static Methods, typing.Final, String Handling, Dunder Methods and Dataclasses through three practical business scenarios.

Set 1 – Customer Master De-duplication

Implemented a customer management program to identify and remove duplicate customer records using normalized email addresses.

Concepts covered:
- Custom classes with __eq__, __hash__, __repr__ and __str__
- Duplicate removal using Python sets
- Frozen Dataclasses and NamedTuple
- String cleaning, case normalization and phone number masking
- String immutability and interning using id()
- Protocol implementation using EmailNotifier and SmsNotifier
- Classmethod as an alternative constructor
- Staticmethod for email validation

Deliverables:
- Customer de-duplication Python program
- Duplicate removal demonstration
- Explanation of __eq__ and __hash__ consistency
- Output screenshots

Set 2 – Invoice Text Formatter

Developed an invoice generation program to format invoice details and compare string-building performance for 1,000 line items.

Concepts covered:
- String concatenation using +=
- String joining using join()
- String building using io.StringIO
- Execution time comparison using perf_counter()
- Invoice formatting using f-strings and triple-quoted templates
- Aligned columns and thousands separators
- __str__ and __repr__ special methods
- typing.Final for tax rate declaration
- Printable Protocol implementation using unrelated classes

Deliverables:
- Invoice formatter Python program
- String performance comparison
- Sample invoice output
- Explanation of special methods, Final and Protocol
- Output screenshots

Set 3 – Attendance Report Generator

Created an attendance report generator to manage learner records, validate attendance data and generate formatted reports.

Concepts covered:
- Learner and Course classes
- __eq__ and __hash__ methods
- Using custom objects as dictionary keys
- String formatting using ljust(), rjust(), center() and format()
- Attendance data parsing and validation
- Handling malformed attendance records
- Frozen Dataclass using @dataclass(frozen=True)
- Staticmethod for learner ID validation
- Classmethod for creating objects from dictionaries

Deliverables:
- Attendance report Python program
- Attendance report output
- Valid and malformed record demonstrations
- Explanation of string immutability and dunder methods
- Output screenshots

Technologies Used

- Python 3
- Visual Studio Code
- Python Standard Library

Key Learning Outcomes

- Understanding Python object equality and hashing
- Working with immutable objects and value-based data
- Using Protocols for structural typing
- Understanding special methods and object representations
- Improving string-building performance
- Formatting and validating string data
- Creating reusable classes using classmethod and staticmethod
- Generating structured reports using Python

Conclusion

Day 13 provided practical experience with advanced Python concepts through customer de-duplication, invoice generation and attendance reporting.

Each set demonstrates how Python features can be applied to solve real-world business problems using simple and structured programming approaches.