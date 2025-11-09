import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)

wine_data = pd.read_csv('C:/Users/nalla/Downloads/winemag-data-130k-v2.csv', index_col=0 )

pd.set_option('display.max_rows', 5)
mean = wine_data.groupby('points').points.mean()
print(mean)

count = wine_data.groupby('points').points.count()
print(count)

min_price = wine_data.groupby('points').price.min()
print(min_price)