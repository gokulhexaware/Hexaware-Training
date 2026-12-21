DAY 16 – EXCEPTION HANDLING AND FUNCTIONAL DATA PROCESSING

This repository contains all three sets of the Day 16 Python assignment completed as part of Hexaware Python Training.

The assignment focuses on exception handling, custom exceptions, context managers, functional data processing, iterators, collections and sales analytics using Python and SQL Server.

SET 1 – PAYMENT FILE INGESTION

Implemented a payment file processing system using CSV files.

Handled ValueError, KeyError and custom InvalidAmountError exceptions while processing payment records.

Created a custom exception hierarchy using PaymentError, ValidationError and ReconciliationError.

Implemented context managers to manage file operations and ensure audit logs are properly closed.

Used comprehensions and Counter to generate error summaries and calculate total payment amounts by payment mode.

Included input files, source code, test cases and error summary reports.

SET 2 – SERVER LOG ANALYTICS

Implemented a server log analytics system using generator functions to read log files lazily.

Handled malformed log records without stopping the complete processing pipeline.

Used itertools.groupby, chain and islice to analyse errors and retrieve the first ten error records.

Used defaultdict to group errors by service and dictionary comprehensions to calculate average response times.

Implemented maximum response time calculations using functools.reduce and the built-in max function.

Compared comprehension-based processing with explicit loops using 100,000 records.

Included sample log files, source code, test cases and comparison notes.

SET 3 – SALES ANALYTICS AND SQL RECONCILIATION

Implemented retail sales analytics using comprehensions, generator expressions, itertools, Counter and statistics.mean.

Calculated revenue per category, top customers, high and low value orders, monthly sales, repeat customers and average basket value.

Implemented multi-level grouping of regions and cities using nested dictionary comprehensions.

Created a custom DataQualityError to identify missing price values while allowing valid records to continue processing.

Used Microsoft SQL Server to execute equivalent sales analytics queries and compare the results with Python calculations.

Included Python source code, sample sales data, SQL reconciliation script, test cases and comparison reports.

TECHNOLOGIES USED

Python
CSV
Exception Handling
Custom Exceptions
Context Managers
Comprehensions
Generator Functions
itertools
collections
functools
statistics
unittest
Microsoft SQL Server
SQL Server Management Studio

CONCLUSION

All three sets demonstrate practical applications of Python exception handling and functional data processing.

The assignment also demonstrates reliable file processing, server log analysis, sales analytics, data quality validation and reconciliation between Python and SQL Server.