
# ==========================================
# TASK 6: BUILD YOUR OWN BRAIN
# Linear Regression from Scratch
# ==========================================

# Import required libraries

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.linear_model import LinearRegression
# Load California Housing Dataset

print("Loading California Housing Dataset...")

housing = fetch_california_housing()

# Convert dataset into a DataFrame

df = pd.DataFrame(
    housing.data,
    columns=housing.feature_names
)

df["Price"] = housing.target

# Display dataset information

print("\nDataset loaded successfully!")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

# ==========================================
# STEP 2: DATA PREPROCESSING
# ==========================================

# Separate input features (X) and target (y)

X = housing.data
y = housing.target

# Split dataset into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("\nTraining and Testing Data:")
print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)
print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)

# Feature Scaling

scaler = StandardScaler()

# Fit scaler ONLY on training data

X_train_scaled = scaler.fit_transform(X_train)

# Apply the same scaling to testing data

X_test_scaled = scaler.transform(X_test)

print("\nFeature scaling completed!")

print("Training data mean (approximately 0):")
print(np.mean(X_train_scaled, axis=0))

print("\nTraining data standard deviation (approximately 1):")
print(np.std(X_train_scaled, axis=0))

# ==========================================
# STEP 3: LINEAR REGRESSION FROM SCRATCH
# ==========================================

class LinearRegressionScratch:

    def __init__(self, learning_rate=0.01, iterations=1000):

        self.learning_rate = learning_rate
        self.iterations = iterations
        self.weights = None
        self.bias = None
        self.loss_history = []

    # Train the model using Gradient Descent

    def fit(self, X, y):

        samples, features = X.shape

        # Initialize weights and bias

        self.weights = np.zeros(features)
        self.bias = 0

        # Gradient Descent

        for i in range(self.iterations):

            # Calculate predictions

            y_predicted = np.dot(X, self.weights) + self.bias

            # Calculate errors

            error = y_predicted - y

            # Calculate gradients

            dw = (2 / samples) * np.dot(X.T, error)
            db = (2 / samples) * np.sum(error)

            # Update weights and bias

            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db

            # Calculate Mean Squared Error

            loss = np.mean(error ** 2)
            self.loss_history.append(loss)

        print("\nModel training completed!")

    # Predict values

    def predict(self, X):

        return np.dot(X, self.weights) + self.bias


# Create and train our model

model = LinearRegressionScratch(
    learning_rate=0.01,
    iterations=1000
)

model.fit(X_train_scaled, y_train)

# Display learned parameters

print("\nLearned Weights:")
print(model.weights)

print("\nLearned Bias:")
print(model.bias)

print("\nFinal Training Loss:")
print(model.loss_history[-1])

# Generate predictions

y_pred_scratch = model.predict(X_test_scaled)

print("\nFirst 10 Predictions:")
print(y_pred_scratch[:10])

print("\nActual Values:")
print(y_test[:10])

# ==========================================
# STEP 4: VISUALIZE GRADIENT DESCENT
# ==========================================

# Plot training loss

plt.figure(figsize=(10, 5))

plt.plot(model.loss_history)

plt.title("Gradient Descent - Training Loss")
plt.xlabel("Iterations")
plt.ylabel("Mean Squared Error (MSE)")
plt.grid(True)

plt.tight_layout()
plt.show()


# ==========================================
# STEP 5: COMPARE LEARNING RATES
# ==========================================

learning_rates = [0.001, 0.01, 0.05]

plt.figure(figsize=(10, 5))

for rate in learning_rates:

    temp_model = LinearRegressionScratch(
        learning_rate=rate,
        iterations=1000
    )

    temp_model.fit(X_train_scaled, y_train)

    plt.plot(
        temp_model.loss_history,
        label=f"Learning Rate = {rate}"
    )

plt.title("Effect of Learning Rate on Gradient Descent")
plt.xlabel("Iterations")
plt.ylabel("Mean Squared Error (MSE)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# ==========================================
# STEP 6: EVALUATE CUSTOM MODEL
# ==========================================

# Calculate evaluation metrics

mse_scratch = mean_squared_error(y_test, y_pred_scratch)

mae_scratch = mean_absolute_error(y_test, y_pred_scratch)

r2_scratch = r2_score(y_test, y_pred_scratch)

# Display results

print("\n========== CUSTOM LINEAR REGRESSION ==========")

print("Mean Squared Error (MSE):", mse_scratch)

print("Mean Absolute Error (MAE):", mae_scratch)

print("R2 Score:", r2_scratch)


# ==========================================
# STEP 7: SCIKIT-LEARN COMPARISON
# ==========================================

# Create and train Scikit-learn model

sklearn_model = LinearRegression()

sklearn_model.fit(X_train_scaled, y_train)

# Generate predictions

y_pred_sklearn = sklearn_model.predict(X_test_scaled)

# Calculate evaluation metrics

mse_sklearn = mean_squared_error(y_test, y_pred_sklearn)
mae_sklearn = mean_absolute_error(y_test, y_pred_sklearn)
r2_sklearn = r2_score(y_test, y_pred_sklearn)

# ==========================================
# STEP 8: FINAL MODEL COMPARISON
# ==========================================

comparison = pd.DataFrame({

    "Metric": ["MSE", "MAE", "R2 Score"],

    "Custom Model": [
        mse_scratch,
        mae_scratch,
        r2_scratch
    ],

    "Scikit-learn Model": [
        mse_sklearn,
        mae_sklearn,
        r2_sklearn
    ]

})

print("\n========== FINAL MODEL COMPARISON ==========")
print(comparison.to_string(index=False))
