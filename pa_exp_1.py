import pandas as pd
print(pd.__version__)

test_data = pd.DataFrame({'col1': [1, 2], 'col2': [3, 4]}, index=['row1', 'row2'])

print("test_data:\n", test_data)
#calculate mean of dataframe for y axis
mean_y = test_data.mean(axis=1)
print("Mean of mean_y along rows:\n", mean_y)
mean_x = test_data.mean(axis=0)
print("Mean of mean_x test_data:\n", mean_x)
