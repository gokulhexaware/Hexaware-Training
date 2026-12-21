
from functools import partial
def calculate_tax(amount, tax_rate):
    return round(amount + amount * tax_rate / 100, 2)
tamil_nadu_tax = partial(calculate_tax, tax_rate=5)
kerala_tax = partial(calculate_tax, tax_rate=8)
karnataka_tax = partial(calculate_tax, tax_rate=10)
