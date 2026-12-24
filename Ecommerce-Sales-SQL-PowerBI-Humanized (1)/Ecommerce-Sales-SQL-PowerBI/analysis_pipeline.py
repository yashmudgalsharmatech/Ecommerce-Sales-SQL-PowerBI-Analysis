import pandas as pd
import numpy as np
import sqlite3
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

total_orders = 5000
start_date = datetime(2025, 1, 1)

categories = {
    'Technology': ['Laptops', 'Smartphones', 'Accessories', 'Monitors'],
    'Furniture': ['Office Chairs', 'Desks', 'Bookcases', 'Tables'],
    'Office Supplies': ['Binders', 'Paper', 'Storage', 'Art Supplies']
}
regions = ['North', 'South', 'East', 'West']
segments = ['Consumer', 'Corporate', 'Home Office']

# Create sample store order records
records = []
for i in range(1, total_orders + 1):
    order_id = f"ORD-{10000 + i}"
    order_date = (start_date + timedelta(days=random.randint(0, 364))).strftime('%Y-%m-%d')
    region = random.choice(regions)
    segment = random.choice(segments)
    category = random.choice(list(categories.keys()))
    sub_category = random.choice(categories[category])
    
    qty = random.randint(1, 8)
    price = round(random.uniform(20, 800), 2) if category == 'Technology' else round(random.uniform(10, 300), 2)
    discount = random.choice([0.0, 0.05, 0.10, 0.15, 0.20, 0.30])
    
    sales = round(qty * price * (1 - discount), 2)
    margin = random.uniform(0.15, 0.35) - (discount * 0.8)
    profit = round(sales * margin, 2)
    
    records.append([order_id, order_date, region, segment, category, sub_category, qty, discount, sales, profit])

cols = ['Order_ID', 'Order_Date', 'Region', 'Segment', 'Category', 'Sub_Category', 'Quantity', 'Discount', 'Sales', 'Profit']
df = pd.DataFrame(records, columns=cols)

# Add a few duplicates and missing profit values to practice data cleaning
df = pd.concat([df, df.iloc[:15]], ignore_index=True)
df.loc[5:14, 'Profit'] = np.nan

df.to_csv('raw_ecommerce_sales.csv', index=False)
print("Saved raw_ecommerce_sales.csv with", len(df), "rows.")

# Clean duplicate orders and fill missing profit values with median
df_clean = df.drop_duplicates(subset=['Order_ID']).copy()
df_clean['Profit'] = df_clean['Profit'].fillna(df_clean['Profit'].median())
df_clean.to_csv('cleaned_ecommerce_sales.csv', index=False)
print("Saved cleaned_ecommerce_sales.csv with", len(df_clean), "rows.")

# Save cleaned table into SQLite database
conn = sqlite3.connect('ecommerce.db')
df_clean.to_sql('sales_data', conn, if_exists='replace', index=False)

# Quick check of category-wise sales and profit
check_sql = '''
SELECT 
    Category,
    COUNT(Order_ID) AS Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Margin_Pct
FROM sales_data
GROUP BY Category
ORDER BY Total_Sales DESC;
'''

summary_df = pd.read_sql_query(check_sql, conn)
print("\nCategory Summary:")
print(summary_df.to_string(index=False))

conn.close()
print("\nDone! Database ecommerce.db is ready.")
