import pandas as pd
import numpy as np

# Load your CSV. Change the filename as required.
df = pd.read_csv('your_file.csv')

# Q1
print(df.groupby('branch')['units_sold'].sum())

# Q2
print(df.groupby('product')['units_sold'].mean())

# Q3
print(df.groupby('branch')['units_sold'].max())

# Q4
print(df.groupby('product')['units_sold'].min())

# Q5
print(df.groupby('branch')['discount_pct'].mean())

# Q6
print(df.groupby('product')['target_units'].sum())

# Q7
print(df.groupby('branch')['delivery_minutes'].mean())

# Q8
print(df.groupby('product')['customer_rating'].max())

# Q9
print(df.groupby('day')['units_sold'].sum())

# Q10
print(df.groupby('branch')['customer_rating'].count())

# Q11
print(df.groupby(['branch', 'product'])['units_sold'].sum())

# Q12
print(df.groupby(['branch', 'product'])['units_sold'].mean())

# Q13
print(df.groupby(['branch', 'product'])['discount_pct'].mean())

# Q14
print(df.groupby(['branch', 'product'])['units_sold'].max())

# Q15
print(df.groupby(['branch', 'product'])['customer_rating'].mean())

# Q16
print(df.groupby('branch')['units_sold'].agg(['sum', 'mean', 'min', 'max', 'std']))

# Q17
print(df.groupby('product').agg(
    total_units_sold=('units_sold', 'sum'),
    average_discount=('discount_pct', 'mean'),
    maximum_rating=('customer_rating', 'max'),
    minimum_delivery_time=('delivery_minutes', 'min')
))

# Q18
print(df.groupby('branch').agg(
    total_records=('customer_rating', 'size'),
    available_ratings=('customer_rating', 'count')
))

# Q19
def sales_range(values):
    return values.max() - values.min()

print(df.groupby('product')['units_sold'].agg(sales_range))

# Q20
print(df.groupby(['branch', 'product'], as_index=False).agg(
    total_units_sold=('units_sold', 'sum'),
    total_target_units=('target_units', 'sum')
))

# Q21
for branch_name, group in df.groupby('branch'):
    print('Branch:', branch_name)
    print(group)
    print('Total units sold:', group['units_sold'].sum())

# Q22
print(df.groupby('product')['units_sold'].quantile([0.25, 0.50, 0.75]))

# Q23
indexed_df = df.set_index(['branch', 'product'])
print(indexed_df.groupby(level='branch')['units_sold'].sum())

# Q24
print(pd.pivot_table(
    df, values='units_sold', index='branch', columns='product',
    aggfunc='sum', fill_value=0, margins=True, margins_name='Total'
))

# Q25
print(pd.pivot_table(
    df, values=['discount_pct', 'customer_rating'],
    index='branch', columns='product', aggfunc='mean'
))

# Q26
print('Before replacement:')
print(df[['branch', 'product', 'customer_rating']])
group_average = df.groupby(['branch', 'product'])[
    'customer_rating'
].transform('mean')
df['customer_rating'] = df['customer_rating'].fillna(group_average)
print('After replacement:')
print(df[['branch', 'product', 'customer_rating']])

# Q27
def weighted_discount(group):
    total_units = group['units_sold'].sum()
    if total_units == 0:
        return np.nan
    return (group['units_sold'] * group['discount_pct']).sum() / total_units

print(df.groupby('branch').apply(weighted_discount))

# Q28 – dataset column is named day (not date)
top_three = df.groupby('branch', group_keys=False).apply(
    lambda group: group.nlargest(3, 'units_sold')
)
print(top_three[['branch', 'product', 'day', 'units_sold']])

# Q29
branch_total = df.groupby('branch')['units_sold'].transform('sum')
df['sales_contribution_pct'] = (df['units_sold'] / branch_total) * 100
print(df[['branch', 'product', 'units_sold', 'sales_contribution_pct']])
print(df.groupby('branch')['sales_contribution_pct'].sum())

# Q30
df['sales_category'] = pd.qcut(
    df['units_sold'],
    q=4,
    labels=['Low Sales', 'Below Average Sales', 'Above Average Sales', 'High Sales']
)
result = df.groupby('sales_category', observed=False).agg(
    total_units_sold=('units_sold', 'sum'),
    average_discount=('discount_pct', 'mean'),
    average_customer_rating=('customer_rating', 'mean'),
    average_delivery_time=('delivery_minutes', 'mean'),
    number_of_records=('units_sold', 'size')
)
print(result)
