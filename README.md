# LinenLane Weekly Sales Report Generator

A Python script that analyzes 8 weeks of retail revenue data for **LinenLane**, evaluates weekly performance against the period average, identifies week-over-week growth periods, and exports a formatted summary report to `weekly_sales_report.txt`.

---

## Project Overview

This project processes dictionary-based weekly revenue figures (`Week 1` through `Week 8`) using modular, type-checked Python functions. It automates core sales metrics and generates both a console summary and a persistent plain-text report.

### Core Features
* **Total & Average Revenue Calculation:** Computes cumulative revenue and mean weekly sales with built-in input type validation (`TypeError` handling).
* **Performance Classification:** Evaluates each week against the overall average and labels it as `"Above average"` or `"Below average"`.
* **Growth Week Detection:** Compares consecutive weeks to identify periods with positive week-over-week revenue growth (`Week 2`, `Week 4`, `Week 5`, `Week 8`).
* **Automated Report Export:** Writes the itemized weekly breakdown and executive summary metrics to `weekly_sales_report.txt`.

---

## Repository Structure

```text
├── sales_report.py           # Main Python script containing analytics functions and report generation
├── weekly_sales_report.txt   # Generated output file with weekly classifications and summary metrics
└── README.md                 # Project documentation