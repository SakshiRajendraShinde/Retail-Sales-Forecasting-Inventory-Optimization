import matplotlib.pyplot as plt
import os

# Create images folder if not exists
os.makedirs("images", exist_ok=True)

def plot_sales(df):
    plt.figure(figsize=(10,5))
    plt.plot(df["date"], df["sales"], label="Sales")
    plt.title("Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()

    # ✅ Save image
    plt.savefig("images/sales_trend.png")

    plt.show()


def plot_predictions(actual, predicted):
    plt.figure(figsize=(10,5))
    plt.plot(actual, label="Actual")
    plt.plot(predicted, label="Predicted")
    plt.title("Actual vs Predicted")
    plt.legend()

    # ✅ Save image
    plt.savefig("images/forecast.png")

    plt.show()
    