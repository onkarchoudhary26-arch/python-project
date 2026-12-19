#End-to-End Sales Data Cleaning & Aggregation
#Series, DataFrames, Indexing, Alignment & Cleaning


import numpy as np

# 1. Create DataFrame with 15 transactions
data = {
    "Order_ID": [101,102,103,104,105,106,107,108,109,110,
                 111,112,113,114,115],
    "Date": ["2026-01-01"] * 15,
    "Region": ["North","South","East","West","North",
               "South","East","West","North","South",
               "East","West","North","South",np.nan],
    "Category": ["Electronics","Clothing","Grocery","Electronics",
                 "Clothing","Grocery","Electronics","Clothing",
                 "Grocery","Electronics","Clothing","Grocery",
                 "Electronics","Clothing",np.nan],
    "Product": ["Laptop","Shirt","Rice","Mouse","Jeans",
                "Oil","Keyboard","Tshirt","Sugar","Mobile",
                "Jacket","Flour","Tablet","Shoes","Watch"],
    "Units_Sold": [2,3,5,4,2,6,3,4,5,2,3,6,2,np.nan,4],
    "Unit_Price": [45000,1200,800,500,1500,200,
                   1000,700,100,20000,2500,300,
                   15000,2000,np.nan]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("===== ORIGINAL DATA =====")
print(df)

# 2. Remove duplicates
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 3. Handle missing values
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

print("\n===== CLEANED DATA =====")
print(df)

# 4. Total Sales using Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n===== TOTAL SALES =====")
print(df[["Order_ID", "Total_Sales"]])

# 5. Data alignment example
units = df["Units_Sold"]
prices = df["Unit_Price"]

print("\nSeries Alignment:")
print(units * prices)

# 6. loc filtering
print("\n===== SALES ABOVE 5000 =====")
print(df.loc[df["Total_Sales"] > 5000])

# 7. iloc indexing
print("\n===== FIRST 5 ROWS =====")
print(df.iloc[:5])

# 8. Group by Region
region_summary = df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print("\n===== REGION SUMMARY =====")
print(region_summary)

# 9. Group by Category
category_summary = df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print("\n===== CATEGORY SUMMARY =====")
print(category_summary)

# 10. Statistical Summary
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

print("\nAnalysis Completed Successfully!")