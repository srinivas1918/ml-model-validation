import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# Load and clean data
melbourne_file_path = 'C:/Users/nalla/Downloads/melb_data.csv'
melbourne_data = pd.read_csv(melbourne_file_path)
melbourne_data = melbourne_data.dropna(axis=0)

# Define target and features
y = melbourne_data.Price
melbourne_features = ['Rooms', 'Bathroom', 'Landsize', 'BuildingArea', 'YearBuilt', 'Lattitude', 'Longtitude']
X = melbourne_data[melbourne_features]

# Split into training and validation sets
X_train, X_valid, y_train, y_valid = train_test_split(X, y, random_state=1)

# Train model
melbourne_model = DecisionTreeRegressor(random_state=1)
melbourne_model.fit(X_train, y_train)

# Predict on validation set
val_predictions = melbourne_model.predict(X_valid)

value_prdicaated = pd.DataFrame({'Actual Price': y_valid.values[:10], 'Predicted Price': val_predictions[:10]})
print("First 10 validation predictions:",value_prdicaated)

data_prdicaated = pd.DataFrame({'Predicted Price': val_predictions[:10], "Actual Price": y_valid.values[:10], **X_valid.head(10)}).head(10)
print("Detailed first 10 validation predictions with features:\n", data_prdicaated)

# Evaluate model
val_mae = mean_absolute_error(y_valid, val_predictions)
print("Validation MAE:", val_mae)