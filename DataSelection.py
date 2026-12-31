import pandas as pd
df =pd.read_excel(r'C:\Users\jagad\Downloads\sales_data_650_rows_13_columns.xlsx')

print(df.iloc[0:4,0:4])

print()

print(df.loc[0:4,'Order ID':'Customer Name'])