
Booking Service Coverage Report

The Booking Service project uses pytest and pytest-cov to measure code coverage.

The BookingDAO and PaymentGateway dependencies are mocked so that the booking service can be tested without connecting to a real database or payment provider.

The test suite covers:
- Successful booking operations
- Seat availability validation
- Payment success and failure
- Database failure handling
- Invalid booking details
- Travel date validation
- Mock interaction verification

The coverage report helps identify business logic that has not been executed during testing.

A coverage target above 90% is used to improve confidence in the booking service.

However, high coverage does not guarantee that the application is completely error-free. It does not prove that all business requirements are correct or that external services will behave correctly in production.
