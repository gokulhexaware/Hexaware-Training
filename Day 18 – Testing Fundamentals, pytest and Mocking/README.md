DAY 18 – TESTING FUNDAMENTALS, PYTEST AND MOCKING

OVERVIEW

This assignment focuses on software testing using Python and pytest. It covers test case design, fixtures, parameterized testing, mocking, exception handling, code coverage, defect reproduction and bug fixing.

SET 1 – LOAN RULES TEST SUITE

Created a pytest-based test suite to validate loan eligibility rules.

Topics Covered:
- Positive, negative, boundary and edge test cases
- Parameterized testing
- Exception handling using pytest.raises
- Function-scoped and module-scoped fixtures
- Smoke and regression testing
- Conditional test skipping
- Code coverage using pytest-cov

SET 2 – BOOKING SERVICE WITH MOCKED DAO

Developed a booking service using mocked database and payment gateway dependencies to test different booking scenarios without requiring actual external services.

Topics Covered:
- Mock and MagicMock
- Return values and side effects
- Payment success and failure scenarios
- Database failure simulation
- Method call verification
- Date and time mocking
- Parameterized seat availability testing
- Code coverage using pytest-cov

SET 3 – DEFECT REPRODUCTION AND FIX

Reproduced and fixed a discount calculation defect in which the coupon discount was accidentally deducted twice when combined with a loyalty discount.

Topics Covered:
- Defect reproduction using pytest
- Before-and-after test execution
- Discount calculation and maximum discount limit
- Boundary value testing
- Exception testing
- Autouse fixtures for resetting shared state
- Manual testing and automated testing
- Performance testing concepts

TECHNOLOGIES USED

Python
pytest
pytest-cov
unittest.mock
Visual Studio Code

LEARNING OUTCOME

Completed practical exercises in software testing using pytest. Gained experience in designing test cases, using fixtures, parameterized testing, mocking dependencies, handling exceptions, measuring code coverage and reproducing and fixing defects.

The assignment helped develop a better understanding of automated testing and how it improves software reliability and helps prevent previously fixed defects from returning.