import pandas as pd
df =pd.read_excel(r'C:\Users\jagad\Downloads\sales_data_650_rows_13_columns.xlsx')

# Checking Null Values
print(df.isnull().sum())

# Dropping Null Values
print(df.dropna())

# Filling Null Values
print(df.fillna(20))