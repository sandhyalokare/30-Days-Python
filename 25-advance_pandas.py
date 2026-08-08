## todays leasion is groupBy, filtering, and sorting

import pandas as pd

df=pd.read_csv("day24_Employee_Data.csv")
# print(df.head())
df["City"] = df["City"].str.strip().str.title()
# Employee from mumbai
# mumbai_emp =df[df["City"]=="Mumbai"]
# print(mumbai_emp)

# high salary employee
# high_salary =df[df["Salary"]>60000]
# print(high_salary)

# Multiple condition
# mumbai_high = df[(df["City"]=="Mumbai") &(df["Salary"]>60000)]
# print(mumbai_high)


# mumbai_pune = df[(df["City"]=="Mumbai") |(df["City"]=="Pune")]
# print(mumbai_pune)

#using isin()
# IT_and_Finance=df[df["Department"].isin(["IT","Finance"])]
# print(IT_and_Finance)

## advance sorting

#sort by salary desecending
# df_sorted_salary =df.sort_values("Salary", ascending=False)

#sort by department then salary
# df_sorted_multi = df.sort_values(["Department","Salary"], ascending=[True,False])
# print(df_sorted_multi)

## GROUP BY OPERATIONS

# Average salary by department
avg_salary = df.groupby("Department")["Salary"].mean()
# print(avg_salary)

#total salary by city
# total_salary = df.groupby("City")["Salary"].sum()
# print(total_salary)

# Employee count by department
# emp_count_dept =df.groupby("Department")["Employee_ID"].count()
# print(emp_count_dept)

## Multiple aggregation
# salary_atats =df.groupby("Department")["Salary"].agg(["min","max","mean","count"])
# print("\n salary stats")
# print(salary_atats)

## Sort Groupby result

sorted_avg_salary =avg_salary.sort_values(ascending=False)
print("\n department by avg salary:")
print(sorted_avg_salary)