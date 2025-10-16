import pandas as pd
from io import StringIO
import matplotlib.pyplot as plt

data = """
Date,Invoice ID,Customer Name,Product,Category,Quantity,Unit Price,Total,Payment Method
2025-10-01,INV001,John Doe,Laptop,Electronics,1,1200,1200,Credit Card
2025-10-01,INV002,Jane Smith,Office Chair,Furniture,2,150,300,PayPal
2025-10-02,INV003,Ali Mwangi,Smartphone,Electronics,1,800,800,Cash
2025-10-03,INV004,Grace Kimani,Desk Lamp,Furniture,3,40,120,Credit Card
2025-10-03,INV005,Samuel Otieno,Headphones,Electronics,2,100,200,Mobile Money
2025-10-04,INV006,Emily Njoroge,Notebook,Stationery,5,5,25,Cash
2025-10-05,INV007,Daniel Kiptoo,Monitor,Electronics,1,300,300,PayPal
2025-10-05,INV008,Faith Wanjiru,Pen,Stationery,10,1.5,15,Credit Card
"""

# Task 1
df = pd.read_csv(StringIO(data))
print(df)
print(df.head())
print(df.dtypes)
print(df.isnull().sum())


# Task 2
print(df.describe())

grouped_data = df.groupby(['Category', 'Payment Method'])['Total'].mean()
print(grouped_data)

df['Date'] = pd.to_datetime(df['Date'])
daily_sales = df.groupby('Date')['Total'].sum().reset_index()

# Line Graph
plt.figure(figsize=(10, 6))
plt.plot(daily_sales['Date'], daily_sales['Total'], marker='o', linestyle='-')
plt.title('Daily Sales Trend')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


category_avg = df.groupby('Category')['Total'].mean().reset_index()

# Bar Graph
plt.figure(figsize=(8, 6))
plt.bar(category_avg['Category'], category_avg['Total'], color='skyblue')
plt.title('Average Sales per Category')
plt.xlabel('Product Category')
plt.ylabel('Average Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Histogram
plt.figure(figsize=(8, 6))
plt.hist(df['Total'], bins=5, color='teal', edgecolor='black')
plt.title('Distribution of Total Sales')
plt.xlabel('Total Sale Amount')
plt.ylabel('Frequency')
plt.grid(True)
plt.tight_layout()
plt.show()


# Scatter Plot
plt.figure(figsize=(8, 6))
plt.scatter(df['Unit Price'], df['Total'],
            color='darkorange', edgecolor='black')
plt.title('Unit Price vs Total Sales')
plt.xlabel('Unit Price')
plt.ylabel('Total Sale Amount')
plt.grid(True)
plt.tight_layout()
plt.show()
