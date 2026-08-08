# functions

# def greet():
#     print("Hello users")


# greet()


# def welcome(name):
#     print("welcome",name)


# welcome("sandhya")


# def add(a,b):
#     print("total",a+b)

# add(30,10)    


#return function

# def add(a,b):
#     return a+b

# sum=add(30,40)
# print(sum)

# def add(a,b):
#     return a+b

# def multiple(x):
#     return x*2

# result= multiple(add(10,20))
# print(result)


# def clean_text(value):
#     return value.strip().title()

# output= clean_text("     MuMnbaI  ")
# print(output)

# def is_valid_email(email):
#     return "@" in email and "." in email
# print(is_valid_email("test@gmail.com"))

def clean_tist(values):
    cleaned=[]
    for v in values:
        cleaned.append(v.strip().title())
    return cleaned
print(clean_tist(["delHI","     MumBai  ","PuNe     "]))
