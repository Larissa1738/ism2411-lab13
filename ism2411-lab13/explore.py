
"""
SELF-ASSESSMENT

1. A boolean filter selects the rows that match condition.
An example of it would be it only showing orders from the south.

2. df["revenue"] returns one column as a Series.
df[["revenue"]] returns one column as a DataFrame.
This matters depending on how you want to work with the data.

3. Pandas makes it easier to organize, filter, and analyze
a lot of data fast without doing everything manually
in Excel.
"""
# Exercise 1: Load the data

import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Filter by region

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# Exercise 3: Top 5 by revenue

top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)

# Exercise 4: Two-condition filter

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())
# Exercise 5: A new column

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())
# Exercise 6: Unique values

print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7: Select columns

selected_columns = df[['region', 'product', 'revenue']]

print(selected_columns.shape)

# Exercise 8: Save

df.to_csv('data/explored.csv', index=False)
