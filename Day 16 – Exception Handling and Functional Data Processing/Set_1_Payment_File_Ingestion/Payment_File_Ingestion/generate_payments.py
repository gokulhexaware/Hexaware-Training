import csv
import os

os.makedirs("data", exist_ok=True)

modes = ["UPI", "CARD", "NETBANKING", "CASH"]
statuses = ["SUCCESS", "FAILED"]

with open("data/payments.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["payment_id", "amount", "payment_mode", "status"])
    for i in range(1, 201):
        amount = 500 + i * 25
        mode = modes[i % 4]
        status = statuses[i % 2]
        if i in (10, 40, 70, 100):
            amount = -amount
        elif i in (20, 50, 80):
            amount = "invalid"
        elif i in (30, 60):
            mode = "WALLET"
        elif i in (90, 120):
            status = "PENDING"
        writer.writerow([i, amount, mode, status])

print("Created payments.csv with 200 records")
