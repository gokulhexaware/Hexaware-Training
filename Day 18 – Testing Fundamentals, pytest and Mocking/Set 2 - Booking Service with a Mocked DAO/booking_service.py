from datetime import datetime
class BookingError(Exception):
    pass
class SeatUnavailableError(BookingError):
    pass
class PaymentError(BookingError):
    pass
class BookingDAO:
    def save(self, booking):
        raise NotImplementedError
class PaymentGateway:
    def charge(self, customer_id, amount):
        raise NotImplementedError
class BookingService:
    def __init__(self, dao, payment_gateway):
        self.dao = dao
        self.payment_gateway = payment_gateway
    def create_booking(self, customer_id, destination, travel_date, seats, available_seats, amount):
        if not isinstance(seats, int) or isinstance(seats, bool) or seats <= 0:
            raise ValueError("Seat count must be a positive integer")
        if not isinstance(available_seats, int) or isinstance(available_seats, bool) or available_seats < 0:
            raise ValueError("Available seats cannot be negative")
        if seats > available_seats:
            raise SeatUnavailableError("Not enough seats available")
        if amount <= 0:
            raise ValueError("Booking amount must be positive")
        if travel_date <= datetime.now():
            raise ValueError("Travel date must be in the future")
        payment_status = self.payment_gateway.charge(customer_id, amount)
        if not payment_status:
            raise PaymentError("Payment failed")
        booking = {
            "customer_id": customer_id,
            "destination": destination,
            "travel_date": travel_date,
            "seats": seats,
            "amount": amount,
            "status": "CONFIRMED"
        }
        return self.dao.save(booking)
