
import csv
from collections import Counter, defaultdict
from .exceptions import PaymentError, ValidationError, ReconciliationError, InvalidAmountError
from .file_manager import AuditFile

def parse_payment(row):
    try:
        payment_id = int(row["payment_id"])
    except KeyError as error:
        raise ValidationError(f"Missing column: {error}") from error
    except (ValueError, TypeError) as error:
        raise ValidationError("Invalid payment ID") from error
    try:
        amount = float(row["amount"])
    except KeyError as error:
        raise ValidationError(f"Missing column: {error}") from error
    except (ValueError, TypeError) as error:
        raise InvalidAmountError(f"Invalid amount for payment {payment_id}") from error
    if amount <= 0:
        cause = ValueError("Amount must be greater than zero")
        raise InvalidAmountError(f"Invalid amount for payment {payment_id}") from cause
    try:
        mode = row["payment_mode"].strip().upper()
        status = row["status"].strip().upper()
    except (KeyError, AttributeError) as error:
        raise ValidationError("Missing or invalid payment field") from error
    if mode not in {"UPI", "CARD", "NETBANKING", "CASH"}:
        raise ValidationError(f"Invalid payment mode: {mode}")
    if status not in {"SUCCESS", "FAILED"}:
        raise ReconciliationError(f"Invalid payment status: {status}")
    return {
        "payment_id": payment_id,
        "amount": amount,
        "payment_mode": mode,
        "status": status
    }

def process_file(filename, audit_filename):
    valid_payments = []
    failures = []
    error_counts = Counter()
    mode_totals = defaultdict(float)
    with open(filename, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        with AuditFile(audit_filename) as audit:
            for line_number, row in enumerate(reader, start=2):
                try:
                    payment = parse_payment(row)
                    valid_payments.append(payment)
                    if payment["status"] == "SUCCESS":
                        mode_totals[payment["payment_mode"]] += payment["amount"]
                except InvalidAmountError as error:
                    error_counts[type(error).__name__] += 1
                    failures.append((line_number, type(error).__name__, str(error)))
                    audit.write(f"Line {line_number}: {error}")
                except ValidationError as error:
                    error_counts[type(error).__name__] += 1
                    failures.append((line_number, type(error).__name__, str(error)))
                    audit.write(f"Line {line_number}: {error}")
                except ReconciliationError as error:
                    error_counts[type(error).__name__] += 1
                    failures.append((line_number, type(error).__name__, str(error)))
                    audit.write(f"Line {line_number}: {error}")
                except PaymentError as error:
                    error_counts[type(error).__name__] += 1
                    failures.append((line_number, type(error).__name__, str(error)))
                    audit.write(f"Line {line_number}: {error}")
    return valid_payments, failures, error_counts, dict(mode_totals)
