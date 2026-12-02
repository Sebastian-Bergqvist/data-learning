# Customer orders data pipeline

A data pipeline that loads customer and order data from CSV files, cleans that data, loads it into SQLite, and generates revenue analysis.

## What it does
- Extracts customer and order data from CSV files
- Cleans the data and calculates total revenue per order
- Writes the cleaned data into an SQLite database
- Runs queries for: customer revenues, top 3 customers by revenue, and all orders from a single city
- Exports customer revenue data to a CSV

## Technologies
- Python
- pandas
- SQLite

## How to run
1. Have Python installed with pandas:
```bash
pip install pandas
```
2. Place `customers.csv`, `orders.csv`, `data_tools.py` and `customer_orders_pipeline.py` in the same folder
3. Run:
```bash
python customer_orders_pipeline.py
```

## Output
- Creates `analytics.db`
- Exports `customer_revenues.csv`

## Notes
This project was designed to practice data pipelines that combine several datasets.