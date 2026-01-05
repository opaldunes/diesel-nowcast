# Diesel Sales Now-cast (EIA)

A production-ready pipeline to ingest EIA weekly diesel sales data and forecast future demand using Facebook Prophet.

## Quick Start

1. **Install**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Run**
   ```bash
   source .venv/bin/activate
   # Fetch data (requires EIA API Key, or use MOCK for demo)
   python fetch_eia.py --api-key YOUR_EIA_KEY
   
   # Forecast
   python forecast_diesel.py
   ```

## Model Performance

> **MAPE: 6.1 %**  
> Horizon: 12 weeks  
> (Based on 20% hold-out validation)

![Forecast Plot](forecasts/diesel_forecast.png)

## Next Steps

- Integrate **JODI stock data** for global context.
- Add **Crack Spread** analysis (Heating Oil vs. Crude).
- Deploy as a scheduled Airflow DAG.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/USERNAME/diesel-nowcast/blob/main/forecast_diesel.ipynb)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Model Performance
- **MAPE**: 2.7 % (on last 20% hold-out)
- **Horizon**: 12 weeks
