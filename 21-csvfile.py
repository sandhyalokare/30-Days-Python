import csv

# with open("day21_sales_data.csv")as f:
#     reader= csv.reader(f)
#     for row in reader:
#         print(row)


# import csv

# # Open the file
# with open("day21_sales_data.csv", mode="r") as f:
#     # skipinitialspace=True automatically removes hidden spaces after commas
#     reader = csv.DictReader(f, skipinitialspace=True)
    
#     for row in reader:
#         # Fixed the column names and corrected "Customer_Name"
#         print(row["Customer_Name"], row["Payment_Type"])

total=0
with open("day21_sales_data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total += int(row["Price"]*int(row[" Quantity"]))
print("total sales:", total)

# mumbai=[]
# with open("day21_sales_data.csv")as f:
#     reader= csv.DictReader(f)
#     for row in reader:
#         if row[" City"]=="Mumbai":
#             mumbai.append(row)
# print(mumbai)            