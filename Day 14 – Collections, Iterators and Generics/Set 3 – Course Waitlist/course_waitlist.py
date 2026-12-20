import heapq
from datetime import datetime
from functools import total_ordering
from dataclasses import dataclass
from typing import Generator
MANDATORY_PREREQUISITES = frozenset({"Python Basics", "Programming Fundamentals"})
@total_ordering
class Learner:
    def __init__(self, learner_id, name, score, senior, completed_courses):
        self.learner_id = learner_id
        self.name = name
        self.score = score
        self.senior = senior
        self.completed_courses = set(completed_courses)
    def sort_key(self):
        return (-self.score, self.name.lower(), self.learner_id)
    def __eq__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.sort_key() == other.sort_key()
    def __lt__(self, other):
        if not isinstance(other, Learner):
            return NotImplemented
        return self.sort_key() < other.sort_key()
    def __str__(self):
        level = "Senior" if self.senior else "Regular"
        return f"{self.learner_id} | {self.name} | Score: {self.score} | {level}"
@dataclass
class Registration:
    learner: Learner
    course: str
    registered_at: datetime
def remove_duplicates(registrations):
    seen = set()
    unique = []
    for registration in sorted(registrations, key=lambda item: item.registered_at):
        key = (registration.learner.learner_id, registration.course)
        if key not in seen:
            seen.add(key)
            unique.append(registration)
    return unique
def check_eligibility(learner):
    return MANDATORY_PREREQUISITES.issubset(learner.completed_courses)
def create_waitlist(registrations):
    waitlist = {}
    for registration in registrations:
        course = registration.course
        if course not in waitlist:
            waitlist[course] = []
        learner = registration.learner
        heapq.heappush(waitlist[course], (-int(learner.senior), registration.registered_at, learner.name.lower(), learner.learner_id, registration))
    return waitlist
def promote_learners(waitlist, available_seats):
    final_roster = []
    remaining = []
    for course, queue in waitlist.items():
        seats = available_seats.get(course, 0)
        while queue:
            registration = heapq.heappop(queue)[4]
            if seats > 0:
                final_roster.append(registration)
                seats -= 1
            else:
                remaining.append(registration)
    return final_roster, remaining
def sort_roster(roster):
    return sorted(roster, key=lambda item: (item.course, -item.learner.score, item.learner.name.lower()))
def generate_batches(roster, batch_size):
    learners = [registration.learner for registration in roster]
    for start in range(0, len(learners), batch_size):
        yield learners[start:start + batch_size]
learners = [
    Learner("L101", "Asha", 92, True, {"Python Basics", "Programming Fundamentals"}),
    Learner("L102", "Bala", 88, False, {"Python Basics", "Programming Fundamentals"}),
    Learner("L103", "Charan", 95, True, {"Python Basics", "Programming Fundamentals"}),
    Learner("L104", "Divya", 91, False, {"Python Basics", "Programming Fundamentals"}),
    Learner("L105", "Eshan", 87, True, {"Python Basics", "Programming Fundamentals"}),
    Learner("L106", "Farah", 94, True, {"Python Basics", "Programming Fundamentals"}),
    Learner("L107", "Giri", 78, False, {"Python Basics", "Programming Fundamentals"}),
    Learner("L108", "Hema", 82, False, {"Python Basics", "Programming Fundamentals"}),
    Learner("L109", "Ishan", 89, True, {"Python Basics", "Programming Fundamentals"}),
    Learner("L110", "Jaya", 90, False, {"Python Basics"})
]
registrations = [
    Registration(learners[0], "Python Advanced", datetime(2026, 12, 1, 9, 0)),
    Registration(learners[1], "Python Advanced", datetime(2026, 12, 1, 9, 5)),
    Registration(learners[2], "Python Advanced", datetime(2026, 12, 1, 9, 10)),
    Registration(learners[3], "Data Analytics", datetime(2026, 12, 1, 9, 15)),
    Registration(learners[4], "Data Analytics", datetime(2026, 12, 1, 9, 20)),
    Registration(learners[5], "Data Analytics", datetime(2026, 12, 1, 9, 25)),
    Registration(learners[6], "Python Advanced", datetime(2026, 12, 1, 9, 30)),
    Registration(learners[7], "Data Analytics", datetime(2026, 12, 1, 9, 35)),
    Registration(learners[8], "Python Advanced", datetime(2026, 12, 1, 9, 40)),
    Registration(learners[9], "Data Analytics", datetime(2026, 12, 1, 9, 45)),
    Registration(learners[0], "Python Advanced", datetime(2026, 12, 1, 10, 0)),
    Registration(learners[4], "Data Analytics", datetime(2026, 12, 1, 10, 5))
]
print("=" * 75)
print("COURSE WAITLIST MANAGEMENT SYSTEM")
print("=" * 75)
print("\nSTEP 1: ORIGINAL REGISTRATIONS")
print(f"Total registrations: {len(registrations)}")
for registration in registrations:
    print(f"{registration.course} | {registration.learner} | Registered: {registration.registered_at:%Y-%m-%d %H:%M}")
unique_registrations = remove_duplicates(registrations)
print("\nSTEP 2: DUPLICATE REGISTRATIONS REMOVED")
print(f"Registrations before removal: {len(registrations)}")
print(f"Registrations after removal: {len(unique_registrations)}")
print(f"Duplicate registrations removed: {len(registrations) - len(unique_registrations)}")
eligible_registrations = [registration for registration in unique_registrations if check_eligibility(registration.learner)]
ineligible_registrations = [registration for registration in unique_registrations if not check_eligibility(registration.learner)]
print("\nSTEP 3: PREREQUISITE ELIGIBILITY")
print(f"Mandatory prerequisites: {', '.join(sorted(MANDATORY_PREREQUISITES))}")
print("\nEligible learners:")
for registration in eligible_registrations:
    print(f"{registration.course} | {registration.learner.name}")
print("\nIneligible learners:")
for registration in ineligible_registrations:
    print(f"{registration.course} | {registration.learner.name}")
print("\nSTEP 4: HEAP-BASED COURSE WAITLIST")
waitlist = create_waitlist(eligible_registrations)
for course, queue in waitlist.items():
    print(f"\n{course}:")
    for entry in sorted(queue):
        registration = entry[4]
        level = "Senior" if registration.learner.senior else "Regular"
        print(f"{registration.learner.name} | {level} | Registered: {registration.registered_at:%H:%M}")
available_seats = {"Python Advanced": 2, "Data Analytics": 2}
final_roster, remaining_waitlist = promote_learners(waitlist, available_seats)
print("\nSTEP 5: PROMOTED LEARNERS")
for registration in final_roster:
    print(f"{registration.course} | {registration.learner}")
print(f"Total learners promoted: {len(final_roster)}")
print("\nREMAINING WAITLIST")
for registration in remaining_waitlist:
    print(f"{registration.course} | {registration.learner}")
print(f"Total learners waiting: {len(remaining_waitlist)}")
sorted_roster = sort_roster(final_roster)
print("\nSTEP 6: FINAL ROSTER SORTED BY COURSE, SCORE AND NAME")
for registration in sorted_roster:
    print(f"{registration.course} | {registration.learner}")
print("\nTOTAL_ORDERING COMPARATOR DEMONSTRATION")
sorted_learners = sorted([registration.learner for registration in final_roster])
for learner in sorted_learners:
    print(learner)
print("\nSTEP 7: GENERATOR-BASED BATCH PROCESSING")
batch_number = 1
for batch in generate_batches(sorted_roster, 2):
    print(f"\nBatch {batch_number}:")
    for learner in batch:
        print(learner)
    batch_number += 1
print("\nSTEP 8: FROZENSET PREREQUISITE CHECK")
for registration in unique_registrations:
    learner = registration.learner
    missing = MANDATORY_PREREQUISITES - learner.completed_courses
    if not missing:
        print(f"{learner.name}: Eligible for {registration.course}")
    else:
        print(f"{learner.name}: Not eligible for {registration.course}, Missing: {', '.join(sorted(missing))}")
print("\nCOURSE WAITLIST MANAGEMENT COMPLETED")
