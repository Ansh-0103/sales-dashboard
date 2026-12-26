# Sales Insights Dashboard

A data analysis project that turns a messy sales file into clear answers a shop owner can use: what sells best, where, and when.

> **Note:** all data in this project is **made-up sample data**. It is not from a real business.

## Status

In progress. The data is cleaned and the questions are planned. The analysis and the dashboard are coming next.

## Questions this dashboard answers

1. What is the total revenue?
2. Which product earns the most?
3. Which city buys the most?
4. How does revenue change month by month?
5. What is the average order value?
6. Which product sells the most units?

## The data

`sales_data.csv` has 246 orders from July to December 2026, with these columns:

| Column | Meaning |
| --- | --- |
| `order_id` | Order number |
| `date` | Order date |
| `product` | Product sold |
| `city` | City of the customer |
| `quantity` | Units in the order |
| `unit_price` | Price of one unit in rupees |
| `amount` | Order total in rupees |

The raw file is messy on purpose: extra spaces, mixed capitals, duplicate rows and some missing or invalid amounts.

## Cleaning

The raw data was cleaned with my own [Spreadsheet Cleaner](https://github.com/Ansh-0103/spreadsheet-cleaner). The cleaned file is `sales_data_clean.csv`:

- 246 rows before, 240 after
- 6 duplicate rows removed
- 7 amounts missing or invalid, reported but not yet filled

## Tools

- Python
- pandas
- (Excel, SQL and Streamlit are planned for later steps)

## Setup

```
pip install -r requirements.txt
```

