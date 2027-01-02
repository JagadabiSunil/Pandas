import pandas as pd
df =pd.read_excel(r'C:\Users\jagad\Downloads\sales_data_650_rows_13_columns.xlsx')

df['Total Amount (INR)'] =df['Total Amount (INR)'].astype(float)
print(df.tail())
