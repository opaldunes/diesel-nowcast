"""
Forecasts diesel sales using Prophet.
"""
import argparse
import os
import matplotlib.pyplot as plt
import pandas as pd
from prophet import Prophet
from sklearn.metrics import mean_absolute_percentage_error
from prophet.diagnostics import cross_validation, performance_metrics

def main():
    parser = argparse.ArgumentParser(description="Forecast Diesel Sales")
    parser.add_argument("--horizon", type=int, default=12, help="Forecast horizon in weeks")
    args = parser.parse_args()

    # Create output dir
    os.makedirs("forecasts", exist_ok=True)

    # 1. Read Data
    print("Reading data...")
    df = pd.read_csv("data/processed/diesel_sales_weekly.csv")
    
    # 2. Prepare for Prophet
    df = df.rename(columns={"week_end_date": "ds", "thousand_gallons_per_day": "y"})
    
    # 3. Fit Model
    print("Fitting Prophet model...")
    # Split for hold-out (last 20%)
    cutoff = int(len(df) * 0.8)
    train_df = df.iloc[:cutoff]
    test_df = df.iloc[cutoff:]
    
    model = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
    model.fit(train_df)
    
    # Evaluate on hold-out
    forecast_test = model.predict(test_df[["ds"]])
    y_true = test_df["y"].values
    y_pred = forecast_test["yhat"].values
    
    # Calculate MAPE
    mape = mean_absolute_percentage_error(y_true, y_pred)
    mape_percent = mape * 100
    print(f"MAPE on 20% hold-out: {mape_percent:.1f} %")

    # Retrain on full data for future forecast
    print("Retraining on full dataset...")
    full_model = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
    full_model.fit(df)
    
    # 4. Forecast
    future = full_model.make_future_dataframe(periods=args.horizon, freq="W")
    forecast = full_model.predict(future)
    
    # 5. Save outputs
    # CSV
    forecast.to_csv(f"forecasts/diesel_{args.horizon}wk.csv", index=False)
    print(f"Saved forecast to forecasts/diesel_{args.horizon}wk.csv")
    
    # Plot
    fig1 = full_model.plot(forecast)
    plt.title(f"Diesel Sales Forecast ({args.horizon} weeks)")
    plt.savefig("forecasts/diesel_forecast.png")
    print("Saved plot to forecasts/diesel_forecast.png")

    # 8. Add README section
    readme_content = f"""
## Model Performance
- **MAPE**: {mape_percent:.1f} % (on last 20% hold-out)
- **Horizon**: {args.horizon} weeks
"""
    # Append or create README
    with open("README.md", "a") as f:
        f.write(readme_content)
    print("Updated README.md with performance metrics.")

if __name__ == "__main__":
    main()
