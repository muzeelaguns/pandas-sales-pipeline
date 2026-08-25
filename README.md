# Pandas Sales Pipeline

An end-to-end sales analysis pipeline built with pandas. 
Loads data from three CSV files, merges them, computes 
revenue and performance metrics, and exports two reports.

## What it does

Merges sales transactions with product details and 
salesperson targets, calculates total revenue per 
salesperson, measures target achievement, and flags 
who is on track vs behind.

## Features

- Loads and merges three CSV files using pandas
- Calculates revenue per product, category, and salesperson
- Identifies best-selling product and highest revenue day
- Computes target achievement percentage per salesperson
- Assigns performance status: On track or Behind
- Exports sales_summary.csv and performance_report.csv

## How to run

1. Clone this repository
2. Install pandas: `pip install pandas`
3. Run: `python sales_pipeline.py`

## Input files

**sales.csv** — transaction records
order_id, product_id, quantity, salesperson, date


**products.csv** — product details
product_id, product_name, price, category


**targets.csv** — monthly targets per salesperson
salesperson, monthly_target


## Sample output
===== PERFORMANCE REPORT =====
salesperson revenue target achievement status
Amina 318500 250000 127.4 On track
Chidi 211600 200000 105.8 On track
Ngozi 96400 150000 64.3 Behind

Best-selling product : Rice (50kg)
Highest revenue day : 2024-01-17



## Technologies used

- Python 3
- pandas


