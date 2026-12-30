# Sales Insights Dashboard

A data analysis project that turns a messy sales file into clear answers a shop owner can use: what sells best, where, and when.

**Live demo:** APP-LINK:https://ansh-sales-dashboard.streamlit.app/

> **Note:** all data in this project is **made-up sample data**. It is not from a real business.

## What it shows

An interactive dashboard with three key numbers (total revenue, average order value, number of orders) and four charts (revenue per product, per city and per month, and units sold per product). A sidebar lets you filter by city, product and month range, and everything updates to match.

## Key findings

- Total revenue is Rs 251,378 across 240 orders, with an average order value of Rs 1,047.41.
- **Headphones** earn the most (Rs 65,956) but sold only 44 units. **Notebooks** sold the most units (171) but earn little (Rs 10,260).
- **Delhi** is the best city (Rs 50,874), and August is the best month (Rs 50,145).
- December looks low only because the data stops around 20 December.

## The data

`sales_data.csv` has 246 orders from July to December 2026. It is messy on purpose: extra spaces, mixed capitals, duplicate rows and missing or invalid amounts.

| Column | Meaning |
| --- | --- |
| `order_id` | Order number |
| `date` | Order date |
| `product` | Product sold |
| `city` | City of the customer |
| `quantity` | Units in the order |
| `unit_price` | Price of one unit in rupees |
| `amount` | Order total in rupees |

## Cleaning

The raw data was cleaned with my own [Spreadsheet Cleaner](https://github.com/Ansh-0103/spreadsheet-cleaner), which produced `sales_data_clean.csv`:

- 246 rows before, 240 after (6 duplicate rows removed)
- 7 amounts were missing or invalid. They are filled with `quantity x unit_price`, after checking that this rule holds for every order that has an amount.

## Files

| File | What it does |
| --- | --- |
| `analysis.py` | Functions that answer each question with pandas |
| `app.py` | The Streamlit dashboard, built on those functions |
| `report.py` | Builds an Excel report, `sales_report.xlsx` |
| `queries.sql` | The same questions answered in SQL (MySQL) |
| `sales_data.csv` | Raw sample data |
| `sales_data_clean.csv` | Cleaned data used by the dashboard |

## Run it on your computer

```
pip install -r requirements.txt
streamlit run app.py
```

To build the Excel report:

```
python report.py
```

## Tools

Python, pandas, openpyxl, Streamlit, SQL (MySQL), Excel.

## Note

The live demo runs on Streamlit Community Cloud's free plan. If nobody has opened it for a while, it may be asleep, so click the button to wake it up and wait a moment.