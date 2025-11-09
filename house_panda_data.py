import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)

house_data = pd.read_csv('C:/Users/nalla/Downloads/melb_data.csv' )

house_data = house_data.dropna(axis=0)

#find average price of houses based on number of rooms
mean_price_per_room = house_data.groupby('Rooms').Price.describe()
print("Mean price per room:\n", mean_price_per_room)

