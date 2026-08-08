# Dictionary

# student={'name':"Rohit",'age':25,'city':"pune"}
# print(student)

#access
# print(student["name"])
# print(student["age"])

## Adding and update
# student["marks"]=85
# student["city"]="mumbai"
# print(student)

#removing
# student.pop("age")
# print(student)

## Dictionsry method

# print(student.keys())
# print(student.values())
# print(student.items())
# print(student.get("name"))

## Looping
# for i in student:
#     print(i,student[i])

## Nested dictionary

# emp={
#     "E101":{"name":"sandhya","city":"Pune"},
#     "E102":{"name":"shruti","city":"Mumbai"}
# }
# print(emp["E101"]["name"])

## MApping

mapper={
    "mombai":"Mumbai",
    "kolkatta":"Kolkata"
}
print(mapper["mombai"])
