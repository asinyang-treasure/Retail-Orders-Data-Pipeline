## Technology Statck Selected
 Python and DuckDB. Lightweight and locally hosted database run though python code.

## Raw data handling and cleaning
Original Data is preserved and unchanged, but was small enough for me to manually look through csv and flag data inconsistencies and nulls.

Data cleaning process was designed to improve data quality while preserving as much original information as possible. Transformations were based on findings from the SQL-based data profiling process and flagged excel file.

## Data Standardization

Leading and trailing whitespace is removed from all source columns to prevent inconsistent comparisons, grouping, and joins.
Empty strings are converted to NULL values.
Customer emails are standardized to lowercase, assuming email addresses are treated as case-insensitive by the business.
Product categories and order statuses are standardized to maintain consistent capitalization.
Currency codes are standardized to uppercase.
Customer and product name capitalization is preserved to avoid modifying meaningful naming conventions.

## Data Type Conversion

All source columns are initially ingested as VARCHAR to preserve their original values and formatting before transformation.
Order, customer, and product IDs are converted to INTEGER, assuming identifiers are numerical and do not contain meaningful leading zeros.

## Missing Customer Information

Rows with missing customer information are kept to preserve data as much as possible

Missing customer values are replaced with the following placeholders:
- Customer ID: -1
- Customer Name: Unknown Customer
- Customer Email: Unknown Email

Assuming missing customer information happens in scenarios where customers checkout as guests

## Missing Order Totals

Missing order total are retained as NULL instead of putting placeholder - keep data accurate

A Boolean column, missing_order_total, is introduced to flag rows with missing financial amounts while preserving remaining information Further clarification is required to determine whether missing order totals are expected for orders that are still processing.

## Duplicate Records

Exact duplicate records are deleted. 

Duplicate rows where order status is changed is kept. Multiple records associated with the same order ID represent changes in order fulfillment status rather than separate transactions. 

Status hierarchy is introduced to determine which associated order_status would be put into order fact table

## Financial Data Integrity

Original order totals are preserved regardless of order status.

Negative order totals are retained because they may represent legitimate returns or refunds. Cancelled order totals are not automatically converted into negative amounts or zero because payment and refund information is not available.

Transactions in different currencies are retained using their original amounts and currency codes. Currency conversion is not performed because exchange rate information was not provided.

Revenue recognition, cancellation treatment, and refund policies require further clarification from the business. Defining these financial policies seemed too risky to assume.


## Data Pipeline Architecture

![Pipeline Architecture](docs/pipeline_architecture.png)

## Running the Pipeline

Install the required dependencies:
- pip install -r requirements.txt

Run the pipeline from the repository root:
- python python/pipeline.py


## Additional Documentation

- [Data Profiling Findings and Solutions](docs/Profiling%20Findings%20and%20Solutions.md)
- [Relational Schema](docs/Proposed%20Schema.png)
- [Future Improvements](docs/Future%20Improvements.md)
- [Business Query Examples](python/business_queries.ipynb)
- [Data Profiling Notebook](python/profiling.ipynb)