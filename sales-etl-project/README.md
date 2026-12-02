# Sales ETL

A simple extract-transform-load pipeline that cleans raw sales data with pandas and loads it into SQLite for analysis.

## What it does
- Extracts raw sales data from a CSV
- Cleans missing values and calculates total revenue per order
- Writes the cleaned data into an SQLite database
- Runs SQL queries for customer revenue and top 3 products by revenue
- Exports the results to CSV

## Technologies
- Python
- pandas
- SQLite

## How to run
1. Have Python installed with pandas:
```bash
pip install pandas
```
2. Place raw_sales.csv in the same folder as sales_etl.py
3. Run:
```bash
python sales_etl.py
```

## Output
- Creates sales.db
- Exports customer_revenue.csv and top_product_revenue.csv

## Notes 
This was an early project designed to practice a basic ETL flow.
