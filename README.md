# CT Cannabis Retail Sales Inferential Analysis

Statistical analysis of Connecticut cannabis retail sales using public data from the Connecticut Open Data Portal (as of November 10, 2026).

## Goal
1. Test whether Adult-Use monthly sales totals differ significantly from Medical.
2. Determine the direction each market is trending.
3. Check for a linear relationship between price per gram and sales.

## Data
- Cannabis Retail Products Sold by Product Type
- Cannabis Retail Sales by Week Ending
- Average Price Per Gram of Usable Cannabis

## Key Results
- **Adult-Use vs Medical**: A t-test on monthly market totals shows Adult-Use sales are substantially and statistically significantly higher than Medical (t = 14.83, p ≈ 0).
- **Market trends**: A multi-linear regression with a year × market interaction shows the markets are moving in opposite directions. Medical is declining (`~`–$361k per year, p < 0.001). Adult-Use is rising (`~`+$274k per year; the year × Adult-Use interaction is significant at p = 0.001). A simple regression of total sales on year is not significant, consistent with the opposing trends.
- **Price per gram**: No detectable linear relationship with monthly sales (R² < 0.001). Median price per gram has declined across years.
- **Product mix**: Flower remains the largest category by total sales; vape is a clear second.

## Figures
- Figure A: Total sales by year and market (diverging trends)
- Figure B: Monthly sales vs. price per gram
- Figure C: Total sales by product type
- Figure D: Price per gram distribution by year

## Notes
Market-level tests used aggregated monthly totals to avoid product-level dependence. The incomplete 2026 year is a limitation for the Adult-Use slope estimate.

## Files
- 1-pager PDF with findings and appendix figures
- Python scripts for data preparation, statistical tests, and regressions
- SQL queries used to extract and aggregate the source data
