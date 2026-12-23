# SWYNEX Data Internship

## Task 1: Data cleaning

The repository contains [the cleaned WTO dataset](WTO_Cleaned_Data.csv) and the WTO dataset cleaning final report.

## Task 2: Exploratory data analysis

The analysis compares Colombia's annual balanced services trade from 2019 to 2025. Values in the source are USD millions.

- [Excel workbook](Colombia_Services_Trade_EDA.xlsx) with three charts and six findings
- [Python analysis](analyze_wto.py)
- [Complete Task 2 package](SWYNEX_Task2_Analysis.zip) with the detailed report, charts, annual summary and project explanation draft

### Findings

1. Exports fell 35.9% in 2020, while imports fell 32.0%.
2. By 2025, exports were 76.1% above 2019 and imports were 50.1% above.
3. Imports exceeded exports every year. The 2025 deficit was $9.32 billion.
4. The United States received 36.6% of 2025 exports.
5. Travel accounted for 42.7% of 2025 exports.
6. Travel accounted for 83.8% of the 2020 export decline.

### Reproduce the analysis

Run `python analyze_wto.py --input WTO_Cleaned_Data.csv --output regenerated` with Python 3. The script checks the selected annual records and reconciles partner and sector totals against World totals.

The analysis excludes separate commercial-services and quarterly series for comparability. Balanced values may be estimates and do not establish causes.
