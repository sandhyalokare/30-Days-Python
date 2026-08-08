import pandas as pd

# ==========================================
# 1. LOAD RAW SALES CSV
# ==========================================

input_file = "raw_sales_data.csv"

df = pd.read_csv(input_file)

print("Original data:")
print(df.head())
print("Shape:", df.shape)


# ==========================================
# 2. CLEAN CUSTOMER NAME, CITY AND STATE
# ==========================================

# Remove extra spaces
df["Customer_Name"] = (
    df["Customer_Name"]
    .astype(str)
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.title()
)

df["City"] = (
    df["City"]
    .astype(str)
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.title()
)

df["State"] = (
    df["State"]
    .astype(str)
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .str.title()
)


# ==========================================
# 3. REMOVE DUPLICATE ORDERS
# ==========================================

df = df.drop_duplicates(subset="Order_ID", keep="first")

print("After removing duplicates:", df.shape)


# ==========================================
# 4. CONVERT NUMERIC COLUMNS
# ==========================================

numeric_columns = [
    "Quantity",
    "Unit_Price",
    "Discount"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")


# Remove rows where important numeric values are missing
df = df.dropna(subset=["Quantity", "Unit_Price", "Discount"])


# ==========================================
# 5. CONVERT ORDER DATE
# ==========================================

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)


# ==========================================
# 6. CALCULATE TOTAL SALES
# ==========================================

df["Total_Sales"] = (
    df["Quantity"] * df["Unit_Price"]
) - df["Discount"]


# ==========================================
# 7. CATEGORIZE ORDERS
# ==========================================

def categorize_order(sales):
    if sales >= 10000:
        return "High"
    elif sales >= 5000:
        return "Medium"
    else:
        return "Low"


df["Order_Value_Category"] = df["Total_Sales"].apply(
    categorize_order
)


# ==========================================
# 8. TOTAL SALES BY CITY
# ==========================================

sales_by_city = (
    df.groupby("City", as_index=False)["Total_Sales"]
    .sum()
    .sort_values("Total_Sales", ascending=False)
)


# ==========================================
# 9. TOTAL SALES BY PRODUCT CATEGORY
# ==========================================

sales_by_category = (
    df.groupby("Product_Category", as_index=False)["Total_Sales"]
    .sum()
    .sort_values("Total_Sales", ascending=False)
)


# ==========================================
# 10. EXPORT CLEANED DATA
# ==========================================

df.to_csv(
    "cleaned_sales_data.csv",
    index=False
)


# ==========================================
# 11. EXPORT SUMMARY REPORTS
# ==========================================

sales_by_city.to_csv(
    "sales_by_city.csv",
    index=False
)

sales_by_category.to_csv(
    "sales_by_product_category.csv",
    index=False
)


# ==========================================
# 12. DISPLAY RESULTS
# ==========================================

print("\n===== CLEANED DATA =====")
print(df.head())

print("\n===== TOTAL SALES BY CITY =====")
print(sales_by_city)

print("\n===== TOTAL SALES BY PRODUCT CATEGORY =====")
print(sales_by_category)

print("\nFiles exported successfully!")