
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
df = pd.read_csv("data/products.csv")

# Create category encoder
encoder = LabelEncoder()
df["category"] = encoder.fit_transform(df["category"])

# Dynamic pricing calculation
demand_factor = (df["demand_score"] - 50) / 500
inventory_factor = (100 - df["inventory_level"]) / 1000
competitor_factor = (
    df["competitor_price"] - df["base_price"]
) / df["base_price"]

season_factor = (df["seasonality"] - 1) * 0.2

df["target_price"] = (
    df["base_price"]
    * (
        1
        + demand_factor
        + inventory_factor
        + competitor_factor * 0.15
        + season_factor
    )
)

# Keep prices within reasonable limits
df["target_price"] = df["target_price"].clip(
    lower=df["base_price"] * 0.8,
    upper=df["base_price"] * 1.3
)

# Select model features
features = [
    "category",
    "base_price",
    "demand_score",
    "inventory_level",
    "competitor_price",
    "seasonality",
    "units_sold"
]

X = df[features]
y = df["target_price"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("\nPRICEPULSE DYNAMIC PRICING MODEL")
print("--------------------------------")
print("Mean Absolute Error:", round(mean_absolute_error(y_test, predictions), 2))
print("R2 Score:", round(r2_score(y_test, predictions), 4))

# Save model files
joblib.dump(model, "price_model.joblib")
joblib.dump(encoder, "category_encoder.joblib")
joblib.dump(features, "model_features.joblib")

print("\nMODEL TRAINED AND SAVED SUCCESSFULLY!")
print("Target: Optimized selling price")
