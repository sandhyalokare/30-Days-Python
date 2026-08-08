import pandas as pd
##1. load data 

df=pd.read_csv("day24_Employee_Data.csv")
# print("\n...Raw dsta")
# print(df.head()
# print("\n--output")
# print(df.tail())

# print("\n shape",df.shape)
# print("\n ",df.columns)
# print(df.info())
print(df.describe())

# ## clean employee names
# df["Employee_Name"] = df["Employee_Name"].str.strip().str.title()
# print(df.head())

# df["City"] = df["City"].str.strip().str.title()
# print(df.head())

# df["Department"] = df["Department"].str.strip().str.title()
# print(df.head())

# print("-------")
# print(df[["Employee_Name","City","Department"]].head())

## Remove duplicates

# print("\n Duplicated rows", df.duplicated().sum())
# df = df.drop_duplicates
# print(df)

## employee from mumbai
mumbai_emp = df[df["City"]=="Mumbai"]

print(mumbai_emp)

## Emplyoee with salary>60000
# high_salary = df[df["Salary"]>60000]
# print(high_salary)

# print("\n Employees from Mumbai:",mumbai_emp.shape[0])
# print("Employee with salary > 60000", high_salary.shape[0])

##sorting
# df_sorted_salary =df.sort_values("Salary", ascending=True)
# print(df_sorted_salary.head())

# df_sorted_year = df.sort_values("Joining_Year")
# print(df_sorted_year.head())

## Adding new columns

## salary category

# df["salary_Category"] = df["Salary"].apply(
#     lambda x: "High" if x >=60000 else "Medium" if x>=50000 else "Low"
# )
# print(df.head())

## Experience 
# df["Experirnce"] = 2025-df["Joining_Year"]
# print(df.head())

## Group by operation

# avg_salary_dept = df.groupby("Department")["Salary"].mean()
# print(avg_salary_dept)

## total salary
# df["City"] = df["City"].str.strip().str.title()
# total_salary_city =df.groupby("City")["Salary"].sum()
# print(total_salary_city.head())

## Emplyoee count by deparment
# count_dept = df.groupby("Department")["Employee_ID"].count()
# print(count_dept.head())

## Export cleaned data - sort by salary(Descending)
# df_sorted_salary = df.sort_values("Salary", ascending=False)
# # print(df_sorted_salary.head())
# df_sorted_salary.to_csv("employee_sorted_by_salary.csv",index=False)

# ## Employee from Mumbai
# df["City"]=df["City"].str.strip().str.title()
# mumbai_emp=df[df["City"]=="Mumbai"]
# mumbai_emp.to_csv("mumbai_emp.csv",index=False)

