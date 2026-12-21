
from datetime import date, datetime, timezone
from models.invoice import Invoice
from services.date_service import calculate_due_date, calculate_overdue_days, next_working_day, find_invoice_by_id, get_invoice, get_overdue_invoices
from utils.timezone_utils import convert_invoice_timestamp, demonstrate_naive_and_aware
invoices = [
    Invoice(201, "Arun", 12000, date(2026, 10, 1), datetime(2026, 10, 1, 10, 0, tzinfo=timezone.utc)),
    Invoice(202, "Bala", 8000, date(2026, 11, 1), datetime(2026, 11, 1, 10, 0, tzinfo=timezone.utc)),
    Invoice(203, "Kavin", 10000, date(2026, 11, 21), datetime(2026, 11, 21, 10, 0, tzinfo=timezone.utc)),
    Invoice(204, "Ravi", 6000, date(2026, 11, 22), datetime(2026, 11, 22, 10, 0, tzinfo=timezone.utc)),
    Invoice(205, "Mani", 15000, date(2026, 10, 15), datetime(2026, 10, 15, 10, 0, tzinfo=timezone.utc))
]
current_date = date(2026, 12, 21)
print("INVOICE DUE-DATE CALCULATOR")
print("\nINVOICE DETAILS")
for invoice in invoices:
    due_date = calculate_due_date(invoice.invoice_date)
    overdue = calculate_overdue_days(invoice.invoice_date, current_date)
    print(f"Invoice {invoice.invoice_id} | Customer: {invoice.customer} | Amount: Rs.{invoice.amount:.2f}")
    print(f"Invoice Date: {invoice.invoice_date} | Due Date: {due_date} | Overdue Days: {overdue}")
print("\nTIMEZONE CONVERSIONS")
timestamps = [
    datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc),
    datetime(2026, 12, 21, 23, 30, tzinfo=timezone.utc),
    datetime(2026, 7, 1, 12, 0, tzinfo=timezone.utc),
    datetime(2026, 12, 1, 12, 0, tzinfo=timezone.utc),
    datetime(2026, 3, 15, 8, 0, tzinfo=timezone.utc)
]
for index, timestamp in enumerate(timestamps, start=1):
    converted = convert_invoice_timestamp(timestamp)
    print(f"\nCase {index}")
    for zone, local_time in converted.items():
        print(f"{zone}: {local_time}")
print("\nNAIVE AND AWARE DATETIME")
demonstrate_naive_and_aware()
print("\nWORKING DAY CALCULATION")
holidays = [date(2026, 12, 25)]
print("Starting Date:", date(2026, 12, 24))
print("Next Working Day:", next_working_day(date(2026, 12, 24), holidays))
print("\nINVOICE SEARCH")
if invoice := find_invoice_by_id(invoices, 202):
    print("Invoice found:", invoice.invoice_id, invoice.customer)
else:
    print("Invoice not found")
if invoice := find_invoice_by_id(invoices, 999):
    print("Invoice found:", invoice.invoice_id)
else:
    print("Invoice not found")
print("\nRESULT-STYLE HANDLING")
print(get_invoice(invoices, 201))
print(get_invoice(invoices, 999))
print("\nOVERDUE INVOICES SORTED BY DAYS AND AMOUNT")
overdue_invoices = get_overdue_invoices(invoices, current_date)
for invoice, days in overdue_invoices:
    print(f"Invoice {invoice.invoice_id} | Customer: {invoice.customer} | Overdue: {days} days | Amount: Rs.{invoice.amount:.2f}")
