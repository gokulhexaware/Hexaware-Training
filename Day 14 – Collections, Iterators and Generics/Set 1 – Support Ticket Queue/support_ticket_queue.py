from dataclasses import dataclass
from datetime import datetime
from collections import Counter, defaultdict
from operator import attrgetter
import heapq
@dataclass(frozen=True)
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool
class UnresolvedTickets:
    def __init__(self, tickets):
        self.tickets = tickets
        self.index = 0
    def __iter__(self):
        self.index = 0
        return self
    def __next__(self):
        while self.index < len(self.tickets):
            ticket = self.tickets[self.index]
            self.index += 1
            if not ticket.resolved:
                return ticket
        raise StopIteration
def remove_duplicates(tickets):
    seen = set()
    unique_tickets = []
    for ticket in sorted(tickets, key=attrgetter("created_at", "ticket_no")):
        identity = (ticket.user, ticket.summary.casefold())
        if identity not in seen:
            seen.add(identity)
            unique_tickets.append(ticket)
    return unique_tickets
def display_ticket(ticket):
    status = "Resolved" if ticket.resolved else "Open"
    return f"#{ticket.ticket_no} | {ticket.user} | {ticket.summary} | P{ticket.priority} | {ticket.created_at:%Y-%m-%d %H:%M} | {ticket.category} | {status}"
tickets = [
    Ticket(101, "Arun", "Cannot login", 5, datetime(2026, 12, 1, 9, 10), "Access", False),
    Ticket(102, "Meena", "Payment failed", 4, datetime(2026, 12, 1, 9, 15), "Payment", False),
    Ticket(103, "Karthik", "App is slow", 2, datetime(2026, 12, 1, 9, 20), "Performance", True),
    Ticket(104, "Divya", "Password reset", 3, datetime(2026, 12, 1, 9, 25), "Access", False),
    Ticket(105, "Arun", "Outlook not opening", 4, datetime(2026, 12, 1, 9, 30), "Email", False),
    Ticket(106, "Rahul", "Email not syncing", 3, datetime(2026, 12, 1, 9, 35), "Email", True),
    Ticket(107, "Priya", "Printer issue", 2, datetime(2026, 12, 1, 9, 40), "Hardware", False),
    Ticket(108, "Vijay", "VPN not connecting", 5, datetime(2026, 12, 1, 9, 45), "Network", False),
    Ticket(109, "Meena", "Refund status", 5, datetime(2026, 12, 1, 9, 50), "Payment", False),
    Ticket(110, "Sanjay", "Software installation", 1, datetime(2026, 12, 1, 9, 55), "Software", True),
    Ticket(111, "Nisha", "Account locked", 4, datetime(2026, 12, 1, 10, 0), "Access", False),
    Ticket(112, "Ajay", "Monitor flickering", 2, datetime(2026, 12, 1, 10, 5), "Hardware", False),
    Ticket(113, "Lakshmi", "WiFi disconnected", 3, datetime(2026, 12, 1, 10, 10), "Network", True),
    Ticket(114, "Ravi", "Cannot open dashboard", 4, datetime(2026, 12, 1, 10, 15), "Software", False),
    Ticket(115, "Priya", "Laptop overheating", 3, datetime(2026, 12, 1, 10, 20), "Hardware", False),
    Ticket(116, "Deepak", "Data not updating", 5, datetime(2026, 12, 1, 10, 25), "Software", False),
    Ticket(117, "Anu", "Slow internet", 2, datetime(2026, 12, 1, 10, 30), "Network", True),
    Ticket(118, "Manoj", "New user access", 3, datetime(2026, 12, 1, 10, 35), "Access", False),
    Ticket(119, "Rohit", "Unable to download report", 4, datetime(2026, 12, 1, 10, 40), "Software", False),
    Ticket(120, "Sara", "Keyboard not working", 2, datetime(2026, 12, 1, 10, 45), "Hardware", True),
    Ticket(121, "Arun", "Cannot login", 5, datetime(2026, 12, 1, 10, 50), "Access", False),
    Ticket(122, "Meena", "Payment failed", 3, datetime(2026, 12, 1, 10, 55), "Payment", True),
    Ticket(123, "Kiran", "Server unavailable", 5, datetime(2026, 12, 1, 11, 0), "Network", False),
    Ticket(124, "Pooja", "App crashes", 4, datetime(2026, 12, 1, 11, 5), "Software", False),
    Ticket(125, "Hari", "Email password issue", 3, datetime(2026, 12, 1, 11, 10), "Email", True),
    Ticket(126, "Nisha", "Account locked", 5, datetime(2026, 12, 1, 11, 15), "Access", False),
    Ticket(127, "Gopal", "Mouse not working", 1, datetime(2026, 12, 1, 11, 20), "Hardware", False),
    Ticket(128, "Ravi", "Cannot open dashboard", 2, datetime(2026, 12, 1, 11, 25), "Software", True),
    Ticket(129, "Deepak", "Data not updating", 4, datetime(2026, 12, 1, 11, 30), "Software", False),
    Ticket(130, "Vijay", "VPN not connecting", 3, datetime(2026, 12, 1, 11, 35), "Network", True)
]
print("SUPPORT TICKET QUEUE")
print("=" * 110)
print("STEP 1: ORIGINAL TICKET DATA")
print(f"Total tickets received: {len(tickets)}")
for ticket in tickets:
    print(display_ticket(ticket))
unique_tickets = remove_duplicates(tickets)
print("\nSTEP 2: DUPLICATE TICKETS REMOVED")
print(f"Tickets before removal: {len(tickets)}")
print(f"Tickets after removal: {len(unique_tickets)}")
print(f"Duplicate tickets removed: {len(tickets) - len(unique_tickets)}")
for ticket in unique_tickets:
    print(display_ticket(ticket))
sorted_tickets = sorted(unique_tickets, key=lambda ticket: (-ticket.priority, *attrgetter("created_at", "ticket_no")(ticket)))
print("\nSTEP 3: TICKETS SORTED BY PRIORITY, CREATED TIME AND TICKET NUMBER")
for ticket in sorted_tickets:
    print(display_ticket(ticket))
work_queue = []
for ticket in unique_tickets:
    heapq.heappush(work_queue, (-ticket.priority, ticket.created_at, ticket.ticket_no, ticket))
print("\nSTEP 4: HEAP-BASED WORK QUEUE")
while work_queue:
    ticket = heapq.heappop(work_queue)[3]
    print(f"Serving {display_ticket(ticket)}")
category_count = Counter(ticket.category for ticket in unique_tickets)
user_count = defaultdict(int)
for ticket in unique_tickets:
    user_count[ticket.user] += 1
print("\nSTEP 5: TICKET COUNT BY CATEGORY")
for category, count in sorted(category_count.items()):
    print(f"{category}: {count}")
print("\nSTEP 6: TICKET COUNT BY USER")
for user, count in sorted(user_count.items()):
    print(f"{user}: {count}")
print("\nSTEP 7: UNRESOLVED TICKETS USING CUSTOM ITERATOR")
unresolved_tickets = UnresolvedTickets(unique_tickets)
for ticket in unresolved_tickets:
    print(display_ticket(ticket))
print(f"\nTotal unresolved tickets: {sum(1 for ticket in unique_tickets if not ticket.resolved)}")
