
from datetime import date, timedelta
from models.invoice import Invoice
def calculate_due_date(invoice_date: date) -> date:
    return invoice_date + timedelta(days=30)
def calculate_overdue_days(invoice_date: date, current_date: date) -> int:
    due_date = calculate_due_date(invoice_date)
    return max(0, (current_date - due_date).days)
def next_working_day(start_date: date, holidays: list[date]) -> date:
    next_day = start_date + timedelta(days=1)
    while next_day.weekday() >= 5 or next_day in holidays:
        next_day += timedelta(days=1)
    return next_day
def find_invoice_by_id(invoices: list[Invoice], invoice_id: int) -> Invoice | None:
    return next((invoice for invoice in invoices if invoice.invoice_id == invoice_id), None)
def get_invoice(invoices: list[Invoice], invoice_id: int):
    invoice = find_invoice_by_id(invoices, invoice_id)
    if invoice is None:
        return {"success": False, "message": "Invoice not found", "invoice": None}
    return {"success": True, "message": "Invoice found", "invoice": invoice}
def get_overdue_invoices(invoices: list[Invoice], current_date: date):
    overdue = [
        (invoice, calculate_overdue_days(invoice.invoice_date, current_date))
        for invoice in invoices
    ]
    overdue = [(invoice, days) for invoice, days in overdue if days > 0]
    return sorted(overdue, key=lambda item: (item[1], item[0].amount), reverse=True)
