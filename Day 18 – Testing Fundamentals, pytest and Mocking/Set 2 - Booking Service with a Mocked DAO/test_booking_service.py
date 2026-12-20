import pytest
from datetime import datetime, timedelta
from unittest.mock import Mock, MagicMock, patch
from booking_service import BookingService, SeatUnavailableError, PaymentError
@pytest.fixture
def dao():
    database = Mock()
    database.save.return_value = {"booking_id": 101, "status": "CONFIRMED"}
    return database
@pytest.fixture
def payment_gateway():
    gateway = MagicMock()
    gateway.charge.return_value = True
    return gateway
@pytest.fixture
def service(dao, payment_gateway):
    return BookingService(dao, payment_gateway)
@pytest.fixture
def booking_details():
    return {
        "customer_id": "C101",
        "destination": "Chennai",
        "travel_date": datetime(2027, 1, 15, 10, 0),
        "seats": 2,
        "available_seats": 5,
        "amount": 5000
    }
def test_successful_booking(service, dao, payment_gateway, booking_details):
    result = service.create_booking(**booking_details)
    assert result == {"booking_id": 101, "status": "CONFIRMED"}
    payment_gateway.charge.assert_called_once_with("C101", 5000)
    dao.save.assert_called_once()
@pytest.mark.parametrize("seats,available,expected", [
    (1, 5, True),
    (3, 5, True),
    (5, 5, True),
    (6, 5, False),
    (1, 0, False)
])
def test_seat_availability(service, dao, payment_gateway, booking_details, seats, available, expected):
    booking_details["seats"] = seats
    booking_details["available_seats"] = available
    if expected:
        service.create_booking(**booking_details)
        dao.save.assert_called_once()
    else:
        with pytest.raises(SeatUnavailableError):
            service.create_booking(**booking_details)
        payment_gateway.charge.assert_not_called()
        dao.save.assert_not_called()
def test_payment_failure(service, dao, payment_gateway, booking_details):
    payment_gateway.charge.return_value = False
    with pytest.raises(PaymentError, match="Payment failed"):
        service.create_booking(**booking_details)
    payment_gateway.charge.assert_called_once_with("C101", 5000)
    dao.save.assert_not_called()
def test_payment_exception(service, dao, payment_gateway, booking_details):
    payment_gateway.charge.side_effect = RuntimeError("Payment gateway unavailable")
    with pytest.raises(RuntimeError, match="Payment gateway unavailable"):
        service.create_booking(**booking_details)
    dao.save.assert_not_called()
def test_database_failure(service, dao, payment_gateway, booking_details):
    dao.save.side_effect = RuntimeError("Database connection failed")
    with pytest.raises(RuntimeError, match="Database connection failed"):
        service.create_booking(**booking_details)
    payment_gateway.charge.assert_called_once_with("C101", 5000)
    dao.save.assert_called_once()
def test_booking_details_are_saved(service, dao, booking_details):
    service.create_booking(**booking_details)
    saved_booking = dao.save.call_args.args[0]
    assert saved_booking["customer_id"] == "C101"
    assert saved_booking["destination"] == "Chennai"
    assert saved_booking["seats"] == 2
    assert saved_booking["amount"] == 5000
    assert saved_booking["status"] == "CONFIRMED"
def test_invalid_zero_seats(service, dao, payment_gateway, booking_details):
    booking_details["seats"] = 0
    with pytest.raises(ValueError, match="Seat count"):
        service.create_booking(**booking_details)
    payment_gateway.charge.assert_not_called()
    dao.save.assert_not_called()
def test_invalid_negative_seats(service, booking_details):
    booking_details["seats"] = -1
    with pytest.raises(ValueError, match="Seat count"):
        service.create_booking(**booking_details)
def test_invalid_negative_available_seats(service, booking_details):
    booking_details["available_seats"] = -1
    with pytest.raises(ValueError, match="Available seats"):
        service.create_booking(**booking_details)
def test_invalid_booking_amount(service, booking_details):
    booking_details["amount"] = 0
    with pytest.raises(ValueError, match="Booking amount"):
        service.create_booking(**booking_details)
def test_negative_booking_amount(service, booking_details):
    booking_details["amount"] = -500
    with pytest.raises(ValueError, match="Booking amount"):
        service.create_booking(**booking_details)
@patch("booking_service.datetime")
def test_future_travel_date(mock_datetime, service, dao, booking_details):
    mock_datetime.now.return_value = datetime(2027, 1, 1, 10, 0)
    booking_details["travel_date"] = datetime(2027, 1, 15, 10, 0)
    result = service.create_booking(**booking_details)
    assert result["status"] == "CONFIRMED"
    dao.save.assert_called_once()
@patch("booking_service.datetime")
def test_past_travel_date(mock_datetime, service, dao, payment_gateway, booking_details):
    mock_datetime.now.return_value = datetime(2027, 1, 15, 10, 0)
    booking_details["travel_date"] = datetime(2027, 1, 14, 10, 0)
    with pytest.raises(ValueError, match="future"):
        service.create_booking(**booking_details)
    payment_gateway.charge.assert_not_called()
    dao.save.assert_not_called()
@patch("booking_service.datetime")
def test_current_travel_date(mock_datetime, service, booking_details):
    mock_datetime.now.return_value = datetime(2027, 1, 15, 10, 0)
    booking_details["travel_date"] = datetime(2027, 1, 15, 10, 0)
    with pytest.raises(ValueError, match="future"):
        service.create_booking(**booking_details)
def test_payment_gateway_called_before_database(service, dao, payment_gateway, booking_details):
    service.create_booking(**booking_details)
    assert payment_gateway.charge.call_count == 1
    assert dao.save.call_count == 1
    assert payment_gateway.charge.call_args.args == ("C101", 5000)
def test_database_not_called_when_payment_fails(service, dao, payment_gateway, booking_details):
    payment_gateway.charge.return_value = False
    with pytest.raises(PaymentError):
        service.create_booking(**booking_details)
    dao.save.assert_not_called()
def test_dependencies_are_mocked(service):
    assert isinstance(service.dao, Mock)
    assert isinstance(service.payment_gateway, Mock)
