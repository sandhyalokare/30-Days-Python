#create tuple
fruits=("Apple","Banana","Mango")
print(fruits)

# index
# print(fruits[0])
# print(fruits[-2])

#sclicing
# nums=(10,20,30,40,50)
# print(nums[1:4])

#looping

# colors=("Red","Blue","Green")
# for c in colors:
#     print(c)

# # ##tuple length
# print(len(colors))

## concatenation
# a=(1,2)
# b=(3,4)
# print(a+b)

## packing ND UNPACKING
# data =("Laptop",45000,"Black")
# product,price,color=data
# print(product,price,color)
# #f string
# print(f"product:{product},price:{price} and color:{color}")

## Nested Tuple inside list
emp= [("E101","Rohit","pune"),("E102","Sneha","Mumbai")]
for eid, name, city in emp:
    print(eid,name,city)
     

