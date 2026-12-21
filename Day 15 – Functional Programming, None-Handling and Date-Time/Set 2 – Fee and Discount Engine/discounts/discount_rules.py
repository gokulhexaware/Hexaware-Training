
class DiscountRule:
    def __init__(self, name, percentage):
        self.name = name
        self.percentage = percentage
    def __call__(self, amount):
        discount = amount * self.percentage / 100
        return round(amount - discount, 2)
early_bird = DiscountRule("Early Bird", 10)
sibling = DiscountRule("Sibling", 5)
scholarship = DiscountRule("Scholarship", 15)
def apply_discounts(amount, rules):
    from functools import reduce
    return reduce(lambda total, rule: rule(total), rules, amount)
