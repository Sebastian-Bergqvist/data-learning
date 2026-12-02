# Data Learning Projects
A collection of small data pipeline projects built while learning Python, pandas, and SQL for data engineering and Python development roles.

## Projects
### Sales ETL
A simple extract-transform-load pipeline that cleans raw sales data with pandas, loads it into SQLite, and produces basic revenue analysis.

- Cleans missing values and calculates order totals
- Loads data into a SQLite database
- Runs aggregate queries and exports results
→ sales-etl-project
``` Markdown
→ [sales-etl-project](./sales-etl-project)
```
### Customer Orders Analysis
A pipeline that combines related customer and order datasets, cleans them with reusable functions, and generates revenue insights.

- Handles multiple CSV files
- Uses helper functions for cleaning (type conversion, missing values, whitespace)
- Joins tables and calculates revenue per customer
- Identifies top customers and filters orders by city
→ customer-orders-project
``` Markdown
→ [customer-orders-project](./customer-orders-project)
```
## Technologies
- Python
- pandas
- SQLite
- Git & GitHub
## About
These projects were created as part of a self-study path focused on practical data skills. Each project includes a README with setup and run instructions.
