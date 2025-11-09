from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

def get_random_forest_mae(X_train, X_valid, y_train, y_valid, n_estimators=500, random_state=2):
    """
    Train a Random Forest Regressor and return the Mean Absolute Error on the validation set.

    Parameters:
    X_train (DataFrame): Training features.
    X_valid (DataFrame): Validation features.
    y_train (Series): Training target.
    y_valid (Series): Validation target.
    n_estimators (int): Number of trees in the forest.
    random_state (int): Random seed for reproducibility.

    Returns:
    float: Mean Absolute Error on the validation set.
    """
    model = RandomForestRegressor(n_estimators=n_estimators, random_state=random_state)
    model.fit(X_train, y_train)
    predictions = model.predict(X_valid)
    mae = mean_absolute_error(y_valid, predictions)
    return mae

def get_random_forest_model(X_train, y_train, n_estimators=500, random_state=1):
    """
    Train and return a Random Forest Regressor model.

    Parameters:
    X_train (DataFrame): Training features.
    y_train (Series): Training target.
    n_estimators (int): Number of trees in the forest.
    random_state (int): Random seed for reproducibility.

    Returns:
    RandomForestRegressor: Trained Random Forest model.
    """
    model = RandomForestRegressor(n_estimators=n_estimators, random_state=random_state)
    model.fit(X_train, y_train)
    return model

# call random forest functions
# Example usage:

import pandas as pd
from sklearn.model_selection import train_test_split
# Load and clean data
data = pd.read_csv('C:/Users/nalla/Downloads/melb_data.csv').dropna()
features = ['Rooms', 'Bathroom', 'Landsize', 'BuildingArea', 'YearBuilt', 'Lattitude', 'Longtitude']
X = data[features]  
y = data['Price']
# Split data
X_train, X_valid, y_train, y_valid = train_test_split(X, y, random_state=1)

mean_absolute_error = get_random_forest_mae(X_train, X_valid, y_train, y_valid)
print("Random Forest Validation MAE:", mean_absolute_error)