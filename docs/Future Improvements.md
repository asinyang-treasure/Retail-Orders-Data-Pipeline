## Future Improvements

The current pipeline was intentionally designed to remain lightweight and maintainable using Python, SQL, and DuckDB. Given additional development time and fewer infrastructure constraints, I would consider the following improvements:

- **Migration to Databricks:** Migrate the pipeline to Databricks to support larger datasets, distributed processing, Delta Lake, and more advanced data engineering capabilities. Databricks was intentionally excluded because distributed processing and cloud deployment were outside the scope of this challenge.

- **Scheduling and Autoscaling:** Utilize Databricks Jobs for automated daily pipeline execution, task orchestration, and failure handling, with autoscaling compute where appropriate.

- **Logging and Monitoring:** Implement execution logs, data quality reports, and automated notifications when pipeline failures or data anomalies occur.

- **Incremental Data Loading:** Process new and updated records instead of rebuilding the entire database during every execution.

- **dbt Integration:** Modularize SQL transformations and implement automated data quality testing, model documentation, and data lineage.

- **Currency Conversion:** Incorporate historical exchange rates to enable accurate financial reporting across multiple currencies.

- **Order Status History:** Introduce timestamps to track order status changes instead of relying on an assumed status hierarchy.

- **Slowly Changing Dimensions:** Preserve historical changes to customer and product information.

- **Flexible Customer Email Modeling:** Support multiple email addresses without enforcing the current two-email limitation.

- **Transactional Processing:** Prevent unsuccessful pipeline executions from leaving partially updated tables.
