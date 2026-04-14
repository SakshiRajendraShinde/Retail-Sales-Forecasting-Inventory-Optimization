import pandas as pd
import numpy as np

np.random.seed(42)

# Parameters
num_days = 365
num_products = 5

dates = pd.date_range(start="2023-01-01", periods=num_days)

data = []

for product_id in range(1, num_products + 1):
    base_demand = np.random.randint(20, 50)

    for date in dates:
        # Seasonality (weekly pattern)
        day_of_week = date.dayofweek
        seasonal = 10 if day_of_week in [5, 6] else 0  # weekends higher

        # Trend
        trend = (date - dates[0]).days * 0.02

        # Random noise
        noise = np.random.normal(0, 5)

        sales = max(0, int(base_demand + seasonal + trend + noise))

        data.append([date, product_id, sales])

df = pd.DataFrame(data, columns=["date", "product_id", "sales"])

# Save dataset
df.to_csv("data/raw/sales.csv", index=False)
print(df.head())

print("✅ Dataset created successfully!")