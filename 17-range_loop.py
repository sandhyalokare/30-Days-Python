# Range and loop

# for i in range(1,6):
#     print(i)


## even 
# for i in range(2,50,2):
#     print(i)

# #odd
# for i in range(2,50,2):
#     print(i)    

# ## countdown
# for i in range(10,0,-1):
#     print(i)

## loop through list using index

# items=["pen","Book","Laptop"]
# for i in range(len(items)):
#     print(i,items[i])

# print("generte emp id:")

# for i in range(1,6):
#     print("emp-",i)

##year list

# year=[]
# for y in range(2015,2026):
#     year.append(y)
# print(year)    

##clean

# cities=["mUMbai","puNE","Delhi"]
# for i in range(len(cities)):
#     cities[i]=cities[i].strip().title()
# print(cities)    

## extract last 4 digit

# ids=["EMP-001177","EMP-002233","EMP-005544"]
# for i in range(len(ids)):
#     print(ids[i][-4:])

for i in range(1,4):
    for j in range(1,4):
        print(f"i value:{i},  j value:{j}")