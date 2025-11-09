import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# Load the data
data = pd.read_csv('C:/Users/nalla/Downloads/melb_data.csv')

# Select target
y = data.Price

# To keep things simple, we'll use only numerical predictors
melb_predictors = data.drop(['Price'], axis=1)
X = melb_predictors.select_dtypes(exclude=['object'])

# Divide data into training and validation subsets
X_train, X_valid, y_train, y_valid = train_test_split(X, y, train_size=0.8, test_size=0.2,
                                                      random_state=0)



# Function for comparing different approaches
def score_dataset(X_train, X_valid, y_train, y_valid):
    model = RandomForestRegressor(n_estimators=10, random_state=0)
    model.fit(X_train, y_train)
    preds = model.predict(X_valid)
    return mean_absolute_error(y_valid, preds)

#Get columns with missing values
missing_val_count_by_column = (X_train.isnull().sum())
print(missing_val_count_by_column[missing_val_count_by_column > 0])
# Drop columns with missing values
cols_with_missing = [col for col in X_train.columns if X_train[col].isnull().any()]
X_train = X_train.drop(cols_with_missing, axis=1)
X_valid = X_valid.drop(cols_with_missing, axis=1)

# Get the MAE score for the dataset
mae = score_dataset(X_train, X_valid, y_train, y_valid)
print("Mean Absolute Error:", mae)

