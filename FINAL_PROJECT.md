# Colombia Services Trade: Final Project

## Project overview

This project studies Colombia's international trade in services from 2019 through 2025 using data from the World Trade Organization (WTO). It combines data preparation, exploratory analysis, and an interactive dashboard to show how exports and imports changed over time, and which service sectors and trading partners contributed most to exports.

## Problem statement

How did Colombia's services trade change from 2019 to 2025, and which partners and service sectors made the largest contributions to exports? The goal is to summarize the patterns clearly so a reader can compare trade flows and explore the data. The analysis describes the data; it does not establish why a change happened or predict future trade.

## Dataset

The source is the WTO's trade-in-services data. The cleaned CSV contains 88,779 rows, with Colombia as the reporting economy, observations from 2019 through 2026, annual and quarterly frequencies, and both the Balanced Trade in Services Dataset (BaTiS) and a separate commercial-services series. Values are reported in millions of US dollars. The file retains WTO indicator, reporting economy, partner economy, product or sector, period, frequency, unit, year, and value fields, and includes cleaned reporting-economy and partner-code fields.

Project files:

- [Cleaned WTO dataset](WTO_Cleaned_Data.csv)
- [Task 1 data-cleaning report](WTO%20dataset%20cleaning%20final%20report.pdf)
- [Task 2 workbook](Colombia_Services_Trade_EDA.xlsx)
- [Task 2 analysis package](SWYNEX_Task2_Analysis.zip)
- [Task 3 interactive dashboard source and instructions](task3_dashboard/)

## Cleaning and preparation

Task 1 produced the cleaned CSV and a separate report describing the cleaning work. The cleaned file keeps the WTO labels and codes needed to identify indicators, reporting and partner economies, sectors, time periods, and values. It also includes cleaned economy-code fields to make partner and reporter records easier to group consistently.

For comparable trend analysis, Task 2 uses annual BaTiS balanced services values from 2019 through 2025. Quarterly rows and the separate commercial-services series are excluded from those comparisons. Total services (`S`) with the World partner is used for overall exports and imports; individual partner rows are used for partner comparisons; and World rows for major sector codes `SA` through `SL` are used for sector comparisons. This avoids mixing totals with overlapping subcategories.

The analysis found no nonnumeric or nonfinite values in the source file. Selected balanced-series keys were unique, and partner and major-sector totals reconciled to World totals within 0.01 million US dollars for each selected year and flow.

## Analysis

Exports and imports were summarized by year. The analysis calculated the trade balance (exports minus imports), percent change, leading export partners, leading major service sectors, and each partner's or sector's share of total exports. The source values are in USD millions; charts and dashboard figures divide by 1,000 and display USD billions.

### Key findings

1. Services exports fell 35.9% in 2020, from $10.06 billion to $6.45 billion. Imports fell 32.0% over the same interval.
2. By 2025, exports were 76.1% above 2019 and imports were 50.1% above 2019. These are changes in reported dollar values.
3. Imports exceeded exports in every year. The trade balance was -$9.32 billion in 2025, compared with -$7.80 billion in 2024.
4. The United States was the largest 2025 export partner at $6.49 billion, or 36.6% of the World total. The five largest partners together accounted for 51.0%.
5. Travel was the largest major export sector in 2025 at $7.56 billion, or 42.7% of total services exports.
6. Travel exports fell 64.6% in 2020. Their $3.03 billion decline accounted for 83.8% of the total export decline.

## Interactive dashboard

The Streamlit dashboard presents KPI cards for exports, imports, trade balance, and export change over a selected year range. It includes an annual exports-and-imports trend, partner and major-sector breakdown charts, and filters for year range, trade flow, and partner economy. The partner and sector charts use the selected flow and the last year in the selected range.

Open the [dashboard project folder](task3_dashboard/) for the Python app, package requirements, and run instructions. The dashboard reads `WTO_Cleaned_Data.csv` from the repository root.

## Business insights

- **Recovery and resilience:** Services exports recovered after the 2020 decline and reached $17.72 billion by 2025. The sharp travel drop shows that services sectors can respond differently to disruptions.
- **Trade balance:** Imports remained above exports throughout the period, and the gap widened in 2025. This is a useful signal for further study of import demand and export opportunities, but the balance alone does not say whether imports are harmful or exports should replace them.
- **Partner concentration:** The United States accounted for over one-third of 2025 service exports, and the five largest partners accounted for about half. This concentration makes major markets important to track and gives diversification a clear place in future analysis.
- **Sector mix:** Travel made up the largest share of 2025 exports. Transport and other business services were also sizeable, suggesting that service-export planning should look across several sectors rather than only total exports.

## Limitations

Values are reported in current US dollars and are not adjusted for inflation or exchange-rate changes. The dashboard covers annual observations from 2019 to 2025, even though the source also contains quarterly observations and 2026 data. The results show associations and trends, not causes. They are not a GDP estimate or forecast.

## Repository and reproducibility

This project is published in the [SWYNEX-Data GitHub repository](https://github.com/Stevenbalibuno/SWYNEX-Data). The dashboard's run command and Python dependencies are documented in [task3_dashboard/README.md](task3_dashboard/README.md) and [task3_dashboard/requirements.txt](task3_dashboard/requirements.txt).

