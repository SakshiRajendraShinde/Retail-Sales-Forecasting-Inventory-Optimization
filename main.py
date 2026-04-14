import sys
import os
import pandas as pd

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import create_features
from src.forecasting import train_model, predict
from src.inventory import calculate_inventory_advanced
from src.visualization import plot_sales, plot_predictions

# ✅ Step 1: Load Data
df = load_data("data/raw/sales.csv")

# ✅ Step 2: Clean Data
df = clean_data(df)

# ✅ Step 3: Plot sales (NOW df exists)
plot_sales(df)

# ✅ Step 4: Feature Engineering
df = create_features(df)

# ✅ Step 5: Prepare data
X = df[["lag_1", "lag_7", "rolling_mean"]]
y = df["sales"]

# ✅ Step 6: Train model
model = train_model(X, y)

# ✅ Step 7: Predict
predictions = predict(model, X)

# ✅ Step 8: Plot predictions
plot_predictions(y, predictions)

# ✅ Step 9: Inventory calculation
ss, rop, eoq, oq = calculate_inventory_advanced(predictions, lead_time=7)

print("Safety Stock:", ss)
print("Reorder Point:", rop)
print("EOQ:", eoq)
print("Order Quantity:", oq)


os.makedirs("outputs", exist_ok=True)

result_df = pd.DataFrame({
    "Metric": ["Safety Stock", "Reorder Point"],
    "Value": [ss, rop]
})

result_df.to_csv("outputs/inventory_results.csv", index=False)