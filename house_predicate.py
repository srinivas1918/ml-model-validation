import pandas as pd
import numpy as np

from sklearn.tree import DecisionTreeRegressor

melbourne_file_path = 'C:/Users/nalla/Downloads/melb_data.csv'
melbourne_data = pd.read_csv(melbourne_file_path)

print(melbourne_data.columns)

malbourne_data = melbourne_data.dropna(axis=0)

y = malbourne_data.Price

melbourne_features = ['Rooms', 'Bathroom', 'Landsize', 'BuildingArea', 'YearBuilt', 'Lattitude', 'Longtitude']
X = malbourne_data[melbourne_features]

print(X.describe())

#print top 10 rows

melbourne_model = DecisionTreeRegressor(random_state=1)

# Fit model
melbourne_model.fit(X, y)

prdictions = melbourne_model.predict(X)




results = pd.DataFrame({'Actual Price': y.values[:10], 'Predicted Price': prdictions[:10]})
print(results)

# print predicted vs features for first 10 rows
res = pd.DataFrame({'Predicted Price': prdictions[:10], "Actual Price": y.values[:10], **X.head(10)}).head(10)
print(res)