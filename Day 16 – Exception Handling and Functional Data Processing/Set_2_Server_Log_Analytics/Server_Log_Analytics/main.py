
from analytics.log_processor import (
    read_logs,
    error_counts_per_hour,
    first_ten_errors,
    group_errors_by_service,
    average_response_time,
    maximum_response_time,
    maximum_using_builtin,
    comprehension_errors,
    loop_errors,
    combined_records
)
from time import perf_counter

def main():
    file_path = "data/server.log"
    records = list(read_logs(file_path))
    print("\nSERVER LOG ANALYTICS")
    print("=" * 45)
    print("\nTOTAL VALID RECORDS:", len(records))
    print("\nERROR COUNTS PER HOUR")
    for hour, count in error_counts_per_hour(records).items():
        print(hour, ":", count)
    print("\nFIRST 10 ERRORS")
    for record in first_ten_errors(records):
        print(record["timestamp"], record["service"], record["message"])
    print("\nERRORS GROUPED BY SERVICE")
    grouped = group_errors_by_service(records)
    for service, errors in grouped.items():
        print(service, ":", len(errors))
    print("\nAVERAGE RESPONSE TIME PER SERVICE")
    for service, average in average_response_time(records).items():
        print(service, ":", average, "ms")
    print("\nMAXIMUM RESPONSE TIME")
    print("Using reduce:", maximum_response_time(records), "ms")
    print("Using max:", maximum_using_builtin(records), "ms")
    print("\nCHAIN EXAMPLE")
    first = records[:3]
    second = records[3:6]
    print("Combined records:", len(combined_records(first, second)))
    print("\nCOMPREHENSION VS LOOP")
    start = perf_counter()
    comprehension_result = comprehension_errors(records * 5000)
    comprehension_time = perf_counter() - start
    start = perf_counter()
    loop_result = loop_errors(records * 5000)
    loop_time = perf_counter() - start
    print("Comprehension errors:", len(comprehension_result))
    print("Loop errors:", len(loop_result))
    print("Comprehension time:", round(comprehension_time, 6), "seconds")
    print("Loop time:", round(loop_time, 6), "seconds")
    print("Both methods produce the same result:", comprehension_result == loop_result)

if __name__ == "__main__":
    main()
