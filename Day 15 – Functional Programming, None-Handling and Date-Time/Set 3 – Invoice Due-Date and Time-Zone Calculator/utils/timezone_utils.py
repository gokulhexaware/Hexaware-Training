
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
def convert_timezone(timestamp: datetime, timezone_name: str) -> datetime:
    if timestamp.tzinfo is None:
        raise ValueError("Timestamp must be timezone-aware")
    return timestamp.astimezone(ZoneInfo(timezone_name))
def convert_invoice_timestamp(timestamp: datetime) -> dict:
    return {
        "UTC": convert_timezone(timestamp, "UTC"),
        "Asia/Kolkata": convert_timezone(timestamp, "Asia/Kolkata"),
        "America/New_York": convert_timezone(timestamp, "America/New_York")
    }
def demonstrate_naive_and_aware():
    naive_time = datetime(2026, 12, 21, 10, 30)
    aware_time = datetime(2026, 12, 21, 10, 30, tzinfo=timezone.utc)
    print("Naive datetime:", naive_time)
    print("Aware datetime:", aware_time)
    print("Converted aware datetime:", convert_timezone(aware_time, "Asia/Kolkata"))
