
from itertools import groupby, chain, islice
from collections import defaultdict
from functools import reduce

def read_logs(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            try:
                parts = line.strip().split("|")
                if len(parts) != 5:
                    raise ValueError("Invalid log format")
                timestamp, level, service, response_time, message = parts
                response_time = float(response_time)
                if response_time < 0:
                    raise ValueError("Negative response time")
                yield {
                    "timestamp": timestamp,
                    "hour": timestamp[:13],
                    "level": level.upper(),
                    "service": service,
                    "response_time": response_time,
                    "message": message
                }
            except (ValueError, IndexError) as error:
                print(f"Malformed line {line_number}: {error}")

def get_error_records(records):
    return (record for record in records if record["level"] == "ERROR")

def error_counts_per_hour(records):
    errors = sorted(get_error_records(records), key=lambda item: item["hour"])
    return {
        hour: sum(1 for _ in group)
        for hour, group in groupby(errors, key=lambda item: item["hour"])
    }

def first_ten_errors(records):
    return list(islice(get_error_records(records), 10))

def group_errors_by_service(records):
    grouped = defaultdict(list)
    for record in get_error_records(records):
        grouped[record["service"]].append(record)
    return grouped

def average_response_time(records):
    grouped = defaultdict(list)
    for record in records:
        grouped[record["service"]].append(record["response_time"])
    return {
        service: round(sum(times) / len(times), 2)
        for service, times in grouped.items()
    }

def maximum_response_time(records):
    times = (record["response_time"] for record in records)
    return reduce(lambda first, second: max(first, second), times, 0)

def maximum_using_builtin(records):
    return max((record["response_time"] for record in records), default=0)

def comprehension_errors(records):
    return [record for record in records if record["level"] == "ERROR"]

def loop_errors(records):
    errors = []
    for record in records:
        if record["level"] == "ERROR":
            errors.append(record)
    return errors

def combined_records(first, second):
    return list(chain(first, second))
