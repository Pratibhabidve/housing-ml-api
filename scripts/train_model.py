import joblib
import pandas as pd

from sklearn.linear_model import LinearRegression

# Load housing dataset
house_data = pd.read_csv("data/House Price Dataset.csv")

# Split input and output
features = house_data.drop(
    ["id", "price"],
    axis=1
)

house_prices = house_data["price"]

# Train model
price_model = LinearRegression()

price_model.fit(
    features,
    house_prices
)

# Save trained model
joblib.dump(
    price_model,
    "model.pkl"
)

print("Model trained and saved successfully.")