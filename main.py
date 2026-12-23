import pandas as pd
df =pd.read_excel(r'S:\Pandas\sales_data_650_rows_13_columns.xlsx')

print(df.head())
print(df.shape)
print(df.tail())
print(df.columns)
print(df.info)
