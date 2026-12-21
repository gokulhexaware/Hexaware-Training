
def create_error_report(error_counts, mode_totals, valid_count, failures, filename):
    with open(filename, "w", encoding="utf-8") as file:
        file.write("PAYMENT FILE INGESTION REPORT\n")
        file.write("============================\n\n")
        file.write(f"Valid payments: {valid_count}\n")
        file.write(f"Failed payments: {len(failures)}\n\n")
        file.write("FAILURES BY ERROR TYPE\n")
        for error_type, count in sorted(error_counts.items()):
            file.write(f"{error_type}: {count}\n")
        file.write("\nTOTAL SUCCESSFUL AMOUNT BY PAYMENT MODE\n")
        for mode, total in sorted(mode_totals.items()):
            file.write(f"{mode}: {total:.2f}\n")
        file.write("\nFAILED ROW DETAILS\n")
        for line, error_type, message in failures:
            file.write(f"Line {line} | {error_type} | {message}\n")
