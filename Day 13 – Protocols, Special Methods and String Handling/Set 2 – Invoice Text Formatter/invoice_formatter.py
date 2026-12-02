
from typing import Final, Protocol
from time import perf_counter
from io import StringIO
TAX_RATE: Final[float] = 0.18
CURRENCY = "₹"
class InvoiceLine:
    def __init__(self, description, quantity, price):
        self.description = description
        self.quantity = quantity
        self.price = price
    @property
    def amount(self):
        return self.quantity * self.price
    def __str__(self):
        return f"{self.description} - {self.quantity} x {CURRENCY}{self.price:,.2f} = {CURRENCY}{self.amount:,.2f}"
    def __repr__(self):
        return f"InvoiceLine(description={self.description!r}, quantity={self.quantity!r}, price={self.price!r})"
class Invoice:
    def __init__(self, invoice_number, customer, lines):
        self.invoice_number = invoice_number
        self.customer = customer
        self.lines = lines
    @property
    def subtotal(self):
        return sum(line.amount for line in self.lines)
    @property
    def tax(self):
        return self.subtotal * TAX_RATE
    @property
    def total(self):
        return self.subtotal + self.tax
    def __str__(self):
        heading = f'{"Description":<18} {"Qty":>4} {"Price":>10} {"Amount":>12}'
        template = """
========================================
              INVOICE
========================================
Invoice Number : {number}
Customer       : {customer}
----------------------------------------
{heading}
----------------------------------------
{items}
----------------------------------------
Subtotal       : {subtotal:>12}
Tax (18%)       : {tax:>12}
Total           : {total:>12}
========================================
"""
        item_rows = []
        for line in self.lines:
            item_rows.append(f"{line.description:<18} {line.quantity:>4} {line.price:>10,.2f} {line.amount:>12,.2f}")
        return template.format(
            number=self.invoice_number,
            customer=self.customer,
            heading=heading,
            items="\n".join(item_rows),
            subtotal=f"{CURRENCY}{self.subtotal:,.2f}",
            tax=f"{CURRENCY}{self.tax:,.2f}",
            total=f"{CURRENCY}{self.total:,.2f}"
        )
    def __repr__(self):
        return f"Invoice(invoice_number={self.invoice_number!r}, customer={self.customer!r}, lines={self.lines!r})"
class Printable(Protocol):
    def get_print_text(self) -> str:
        ...
class CustomerReceipt:
    def __init__(self, customer, amount):
        self.customer = customer
        self.amount = amount
    def get_print_text(self):
        return f"Receipt for {self.customer}: {CURRENCY}{self.amount:,.2f}"
class PaymentSummary:
    def __init__(self, payment_id, amount):
        self.payment_id = payment_id
        self.amount = amount
    def get_print_text(self):
        return f"Payment ID: {self.payment_id}, Amount: {CURRENCY}{self.amount:,.2f}"
def print_document(document: Printable):
    print(document.get_print_text())
def build_with_plus(items):
    result = ""
    for item in items:
        result += item
    return result
def build_with_join(items):
    return "".join(items)
def build_with_stringio(items):
    output = StringIO()
    for item in items:
        output.write(item)
    return output.getvalue()
print("INVOICE TEXT FORMATTER")
print("\n1. STRING PERFORMANCE COMPARISON")
items = [f"Item {i:04d} | Product description | Quantity: 2 | Amount: {i * 150:.2f}\n" for i in range(1, 1001)]
start = perf_counter()
plus_result = build_with_plus(items)
plus_time = perf_counter() - start
start = perf_counter()
join_result = build_with_join(items)
join_time = perf_counter() - start
start = perf_counter()
stringio_result = build_with_stringio(items)
stringio_time = perf_counter() - start
print("Number of line items:", len(items))
print(f"Using +=       : {plus_time:.6f} seconds")
print(f"Using join()   : {join_time:.6f} seconds")
print(f"Using StringIO : {stringio_time:.6f} seconds")
print("All methods produce same result:", plus_result == join_result == stringio_result)
print("\n2. SAMPLE INVOICE OUTPUT")
invoice_lines = [
    InvoiceLine("Laptop", 2, 45000),
    InvoiceLine("Keyboard", 3, 1200),
    InvoiceLine("Mouse", 2, 750)
]
invoice = Invoice("INV1001", "Asha Kumar", invoice_lines)
print(invoice)
print("\n3. SPECIAL METHODS")
print("Invoice string:", str(invoice))
print("Invoice representation:", repr(invoice))
print("InvoiceLine string:", str(invoice_lines[0]))
print("InvoiceLine representation:", repr(invoice_lines[0]))
print("\n4. FINAL TAX RATE")
print("Tax rate:", TAX_RATE)
print("Tax amount:", f"{CURRENCY}{invoice.tax:,.2f}")
print("TAX_RATE is declared as Final and should not be reassigned")
print("\n5. PRINTABLE PROTOCOL")
receipt = CustomerReceipt("Asha Kumar", 2500)
payment = PaymentSummary("PAY1001", 2500)
print_document(receipt)
print_document(payment)
print("\nINVOICE GENERATION COMPLETED")
