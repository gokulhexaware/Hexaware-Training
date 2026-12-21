DAY 15 – FUNCTIONAL PROGRAMMING, NONE-HANDLING AND DATE-TIME

This repository contains all three sets of the Day 15 Python assignment completed as part of Hexaware Python Training.

The assignment focuses on applying functional programming concepts, handling missing values safely, working with dates and time zones, and writing reusable Python code.

SET 1 – ORDER VALIDATION RULES

Implemented order validation using small callable functions for amount, pincode, stock availability, coupon expiry and payment mode.

Used lambda functions, filter(), map(), functools.reduce(), and custom and_, or_ and negate helpers to process orders.

Implemented tax calculations using functools.partial and demonstrated safe None-handling using guard clauses and Result-style responses.

Included test cases for valid, invalid and boundary conditions.

SET 2 – FEE AND DISCOUNT ENGINE

Created a reusable discount engine using callable classes and the __call__ method.

Implemented early-bird, sibling and scholarship discounts and applied multiple discounts using functools.reduce().

Compared procedural programming with functional programming using comprehensions, filter() and map().

Demonstrated bound methods, constructor references, dictionary-based function dispatch and closure late-binding behaviour.

Included unit-test-style assertions to verify the discount calculations and functional behaviour.

SET 3 – INVOICE DUE-DATE AND TIME-ZONE CALCULATOR

Implemented invoice due-date calculation using datetime and timedelta.

Calculated overdue days and identified the next working day while considering weekends and holidays.

Used zoneinfo to convert timestamps between UTC, Asia/Kolkata and America/New_York.

Demonstrated the difference between naive and timezone-aware datetime objects.

Implemented safe invoice lookup, None-handling and sorting of overdue invoices based on overdue days and invoice amount.

Included test cases covering date boundaries, overdue calculations and multiple time-zone scenarios.

TECHNOLOGIES USED

Python 3
datetime
zoneinfo
functools
lambda functions
map() and filter()
reduce()
unittest

PROJECT STRUCTURE

Day 15
Set 1 – Order Validation Rules
Set 2 – Fee and Discount Engine
Set 3 – Invoice Due-Date and Time-Zone Calculator

CONCLUSION

All three sets demonstrate practical applications of Python functional programming, reusable callables, safe data handling, date calculations and time-zone conversions.

Each set includes organised source code, test cases and execution examples to demonstrate the implemented concepts.