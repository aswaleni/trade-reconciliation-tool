# Automated Trade Reconciliation Tool (Python & SQL)
All data is synthetic or made-up sample data.

- reconciliation.py: finds duplicate, blank, missing and mismatched trades in 100,000 rows, with an Excel report
- sql_checks.py: the same four checks in SQL, on a small sample
- split_check.py: flags conversion prices not updated after a stock split
- valuation_chart.py: convertible bond parity, premium and chart

To run: pip install pandas numpy openpyxl matplotlib

![Premium vs parity](premium_chart.png)
