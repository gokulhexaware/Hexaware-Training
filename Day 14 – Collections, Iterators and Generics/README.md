Day 14 – Collections, Iterators and Generics

Hexaware Python Training – Day 14 Assignment

This assignment focuses on Python collections, sorting techniques, iterators, generators and generic programming through three practical business scenarios.

Set 1 – Support Ticket Queue

Developed a support ticket management system to organize and process service desk tickets efficiently.

Key Implementations:
- Removed duplicate tickets using sets while retaining the earliest ticket.
- Sorted tickets by priority, creation time and ticket number.
- Implemented a priority-based work queue using `heapq`.
- Used `Counter` and `defaultdict` to generate category-wise and user-wise ticket reports.
- Created a custom iterator using `__iter__()` and `__next__()` to retrieve unresolved tickets.
- Included sample data containing 30 support tickets.

File: support_ticket_queue.py

Set 2 – Retail Inventory Manager

Developed an inventory management system to maintain product stock, handle stock movements and manage supplier information.

Key Implementations:
- Used dictionaries for SKU-based inventory management.
- Implemented adding, updating, removing and low-stock listing operations.
- Sorted products using tuple-based sorting keys.
- Demonstrated `functools.total_ordering` for Product comparisons.
- Used `deque` to maintain the latest 10 stock movements.
- Created a generic `Repository[T]` using `typing.Generic` and `TypeVar`.
- Used the generic repository for both Product and Supplier.
- Demonstrated integer caching and the difference between `is` and `==`.

Files
- retail_inventory_manager.py
- collection_notes.txt

Set 3 – Course Waitlist

Developed a course registration and waitlist management system to handle limited seats and prioritize learner promotions.

Key Implementations:
- Implemented a priority-based waitlist using `heapq`.
- Prioritized senior learners and earlier registrations.
- Removed duplicate registrations using sets.
- Sorted the final roster by course, score and learner name.
- Demonstrated comparator-style sorting using `total_ordering`.
- Implemented generator-based lazy batch processing using `yield`.
- Used `frozenset` to maintain mandatory prerequisites.
- Checked learner eligibility using set operations.

File:course_waitlist.py

Concepts Practiced

- Python Lists, Tuples, Sets and Dictionaries
- Sorting with Key Functions
- `operator.attrgetter`
- `functools.total_ordering`
- `collections.Counter`
- `collections.defaultdict`
- `collections.deque`
- `heapq`
- Custom Iterator Protocol
- Generators and Lazy Evaluation
- `typing.Generic` and `TypeVar`
- `frozenset`
- Integer Caching and Object Identity

Technologies Used

- Python 3
- Visual Studio Code
- Python Standard Library

Learning Outcome

Through these three practical scenarios, I gained hands-on experience in choosing appropriate Python collections, implementing efficient sorting and priority queues, building custom iterators and generators, and working with reusable generic classes.

