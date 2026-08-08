import pandas as pd
from datetime import datetime

# Load the CSV file
df = pd.read_csv("day24_Employee_Data.csv")

# 1. Clean names and cities
df["Employee_Name"] = (
    df["Employee_Name"]
    .astype(str)
    .str.strip()      # Remove leading/trailing spaces
    .str.title()      # Convert to Title Case
)

df["City"] = (
    df["City"]
    .astype(str)
    .str.strip()
    .str.title()
)

# 2. Remove duplicate rows
# df = df.drop_duplicates()

# (Optional) Remove duplicates based on Employee_ID only
df = df.drop_duplicates(subset=["Employee_ID"])

# 3. Add Experience column
current_year = datetime.now().year
df["Experience"] = current_year - df["Joining_Year"]

# Save the cleaned data
df.to_csv("day24_Employee_Data_Cleaned.csv", index=False)

# Display the first few rows
print(df.head())