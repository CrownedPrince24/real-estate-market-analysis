# Real Estate Market Analysis (Python & SQL)

**Cleaning, joining and profiling a property-sales database to understand who buys, where, and at what price**

This is the capstone project of the **365 Data Science Data Analyst Career Track** (completed May 2024; certificate DD-5716BD7C7C). It works through 267 properties across five buildings, a customer table of individuals and companies in 8 countries, and 195 completed sales.

![Summary](reports/figures/summary.png)

## What I did
1. **Data cleaning (Pandas)**
   - Fixed a hidden byte-order mark in column names (`﻿id` → `id`)
   - Cast IDs to strings so they can never be used in arithmetic
   - Replaced Excel's `#NUM!` placeholders with proper nulls and parsed sale dates
   - Turned `"$245,000"`-style prices into floats by stripping `$` and thousands separators
   - Recoded `status` to a binary `sold` flag, `mortgage` to 0/1 and `sex` to codes, keeping missing values as `NA`
2. **Joining the tables:** found that unsold properties had blank customer IDs, mapped them to `NA`, then left-joined properties to customers (`sql/` holds the equivalent MySQL schema and join).
3. **Caught a data-quality bug:** "USA" appeared as **two** separate countries because of hidden whitespace. Fixing it merged 165 + 12 sales into the correct 177.
4. **Descriptive statistics:** totals and averages by building, country and state; frequency, relative and cumulative frequency of sales by state.
5. **Analysis:** age at purchase (from birth and sale dates), age and price bands, sold vs unsold inventory, and the covariance and correlation of buyer age with price.

## Findings
- **195 of 267 properties sold (73%).** The US accounts for 177 sales; the rest are spread across 7 other countries.
- **California alone is 66.7%** of US sales; California, Nevada and Colorado together are 82.5%.
- Buyers cluster between **31 and 59 years old**, peaking at **36–42** (33 sales).
- Most stock sits in the **$202k–244k** band (88 properties, 68 sold). The **top price band sold worst** (3 of 9), which points to over-priced premium units.
- Buyer age and price have a **weak negative correlation (r = −0.20)**, so age alone is a poor predictor of what a buyer will spend.
- Average deal satisfaction is similar across buildings (3.5–3.9 out of 5). Building 4 has the highest average price and satisfaction.

## Files
| Path | What it is |
|---|---|
| `notebooks/real_estate_market_analysis.ipynb` | The full analysis, with all outputs saved |
| `sql/combine_properties_customers.sql` | MySQL schema and join of the two tables |
| `src/summary_figures.py` | Draws the summary figure from the notebook's saved outputs |

The raw CSVs are course material from 365 Data Science and aren't redistributed here. The notebook's saved outputs show every intermediate result.

---
Author: **Obarinde Abayomi-Rufai**, data analyst and machine learning engineer · [abayomiobarinde.com](https://www.abayomiobarinde.com) · [LinkedIn](https://www.linkedin.com/in/abayomi-rufai-obarinde/)
