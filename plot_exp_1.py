

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# Load and clean data
data = pd.read_csv('C:/Users/nalla/Downloads/melb_data.csv').dropna()
features = ['Rooms', 'Bathroom', 'Landsize', 'BuildingArea', 'YearBuilt', 'Lattitude', 'Longtitude']
X = data[features]
y = data['Price']

# Split data
X_train, X_valid, y_train, y_valid = train_test_split(X, y, random_state=1)

# Track errors
depths = range(1, 21)
train_mae = []
valid_mae = []

for d in depths:
    model = DecisionTreeRegressor(max_depth=d, random_state=1)
    model.fit(X_train, y_train)
    train_mae.append(mean_absolute_error(y_train, model.predict(X_train)))
    valid_mae.append(mean_absolute_error(y_valid, model.predict(X_valid)))

# Plot
plt.figure(figsize=(10, 6))
plt.plot(depths, train_mae, label='Training MAE', marker='o')
plt.plot(depths, valid_mae, label='Validation MAE', marker='x')
plt.xlabel('Tree Depth')
plt.ylabel('Mean Absolute Error')
plt.title('Underfitting vs Overfitting in Decision Trees')
plt.legend()
plt.grid(True)
plt.show()

plt.show(block=True)
plt.savefig("tree_depth_mae_plot.png")
