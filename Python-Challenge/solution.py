import pandas as pd

#correct the address feild here
df = pd.read_csv(
    "sales_data.csv",
    names=[
        "Order ID",
        "Product",
        "Quantity Ordered",
        "Price Each",
        "Order Date",
        "Street",
        "City",
        "State Zip"
    ],
    header=0
)

df["Purchase Address"] = (
    df["Street"].fillna("") + ", " +
    df["City"].fillna("") + ", " +
    df["State Zip"].fillna("")
)

df = df.drop(columns=["Street", "City", "State Zip"])

#drop NaN values row in Order Id and Product
df = df.dropna(subset=['Order ID','Product'])

#fill price value with mean price value to null vale
df["Price Each"] = df["Price Each"].fillna(
    df.groupby("Product")["Price Each"].transform("mean") #here transform preserve original rows.
)

#correct the date format
df['Order Date'] = pd.to_datetime(df['Order Date'], format='mixed')

df['Total Sales'] = df['Quantity Ordered'] * df['Price Each']

df["Month"] = df["Order Date"].dt.month

Monthly_Revenue = df.groupby("Month")["Total Sales"].sum()

print("==MONTHLY REVENUE==")
print(Monthly_Revenue)

product_month = df.groupby(["Month", "Product"])["Quantity Ordered"].sum().reset_index() #here reset index convert group by result to tables.

best_selling = product_month.loc[ #here loc fetch data from row_index.
    product_month.groupby("Month")["Quantity Ordered"].idxmax() # here idmax() function return the row_index usse value is max.
]

print("==BEST_SELLING==")
print(best_selling)

df.to_csv('cleaned_sales.csv', index=False)