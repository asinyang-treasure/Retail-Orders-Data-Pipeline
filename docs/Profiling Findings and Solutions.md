**Check for nulls:**

Found 4 total null values. customer\_id, customer\_name, customer\_email in order\_id 1015. And order\_amount in order\_id 1019.

**Proposed solutions:** 

To account for future ingestions --> Replace missing customer data  with placeholder (Example: Customer Name Unavailable). Possibly can be due to guest checkouts where certain information is not required?



**Check for duplicates:**

Found 1 exact duplicate row for order\_id 1014, and similar rows for order\_id 1010.

**Proposed solutions:**

Delete exact duplicate rows. Keep similar rows for now as business rules are not defined for how to handle order status changes



**Check for consistency in customers emails and ids:**

Customer IDs 1 and 7 are associated with multiple email values. Customer 1 appears to have used different email addresses across 3 orders, while customer 7's email format seems to be inconsistent with other emails (Fully capitalized).

**Proposed Solutions:**

standardize emails --> Only lowercase

Separate table for customer emails. Assuming that customers can have a maximum of two associated email addresses. Further clarification from the business is required to determine whether multiple email addresses are supported and how the primary email should be identified.



**Check for consistency in product and product ids:**

Product id 101 is associated with two different product names: Laptop and Laptop Pro and product id 104 is associated with two differently formatted categories: Electronics(Capitalized) and electronics.

**Proposed Solutions:**

Retain and flag the conflicting product names for further investigation, as business rules have not been defined for product renaming or product ID assignment.

Standardize product category capitalization to prevent inconsistent grouping during business reporting (All start with uppercase).



**Check for consistency in orders and customers, products, amount(cost), order date, currency, and order status**

Only order id 1010 returned. As previously established, keep similar rows for now.



**Business Questions:**

1. Can the same order appear multiple times in an export as its status changes?

2\. How are different order statuses treated for the same order? Maybe include a timestamp to determine each order history?

3\. Can customers have multiple email addresses associated with their accounts?

4\. Should the customer dimension retain historical email addresses or only the most recent email address?

5\. Can existing products be renamed while retaining the same product ID?

6\. Can different product models share the same product ID? (Probably not)

