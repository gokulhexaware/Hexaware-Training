
import os
from payment.processor import process_file
from payment.report import create_error_report

os.makedirs("reports", exist_ok=True)

input_file = "data/payments.csv"
audit_file = "reports/audit.log"
report_file = "reports/error_summary.txt"

if not os.path.exists(input_file):
    raise FileNotFoundError("payments.csv not found. Run generate_payments.py first.")

valid_payments, failures, error_counts, mode_totals = process_file(input_file, audit_file)

create_error_report(error_counts, mode_totals, len(valid_payments), failures, report_file)

print("PAYMENT FILE INGESTION")
print("----------------------")
print("Total records:", len(valid_payments) + len(failures))
print("Valid records:", len(valid_payments))
print("Failed records:", len(failures))
print("\nFailures by error type:")
for error_type, count in error_counts.items():
    print(error_type, ":", count)
print("\nSuccessful amount by payment mode:")
for mode, total in mode_totals.items():
    print(mode, ":", round(total, 2))
print("\nError report saved to:", report_file)
print("Audit log saved to:", audit_file)
