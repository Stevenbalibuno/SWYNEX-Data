# Task 3: Colombia Services Trade Dashboard

This Streamlit dashboard explores Colombia's annual balanced services trade from 2019 through 2025, using the cleaned WTO BaTiS data stored at the repository root.

## Features

- KPI cards for services exports, imports, trade balance, and export change over the selected period
- Annual exports and imports trend chart
- Partner economy and major-sector breakdown charts
- Filters for year range, trade flow, and partner economy
- Annual totals table

Values are shown in billions of US dollars. The annual chart compares exports and imports; the partner and sector charts respond to the selected trade flow and the last year in the selected year range.

## Run locally

From the repository root, install the dependencies and start the dashboard:

```powershell
python -m pip install -r task3_dashboard/requirements.txt
python -m streamlit run task3_dashboard/dashboard.py
```

The dashboard expects `WTO_Cleaned_Data.csv` at the repository root.
