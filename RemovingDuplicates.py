import pandas as pd
df =pd.read_excel(r'C:\Users\jagad\Downloads\sales_data_650_rows_13_columns.xlsx')

print(df.drop_duplicates())