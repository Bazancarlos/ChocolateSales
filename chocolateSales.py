import pandas as pd 

df = pd.read_csv('Chocolate Sales (2).csv')


df['Amount'] = df['Amount'].replace(r'[\$,]','',regex=True).astype(float)

df['Date']= pd.to_datetime(df['Date'], dayfirst=True)

df['YearMonth']= df['Date'].dt.to_period('M')

df['Cost'] = df['Amount'] * 0.7

df['Profit'] = df['Amount']-df['Cost']

print(df.head())

df.to_csv('cleanChocolateSales.csv', index =False)

