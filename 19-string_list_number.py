# string functions

# text= "banana"
# print(text.count("a"))


# print("hello.py".startswith("h"))

# print("123".isdigit())
# print("abc".isalpha())
# print("A123".isalnum())

# print("line1\nline2\nline3")

# print("line1\nline2\nline3".splitlines())

#-----------list function----------

# nums =[5,2,3,1]
# nums.sort()
# print(nums)

# fruits =["Banana","Apple","Mango"]
# print(sorted(fruits))

# marks =[10,20,30]
# print(min(marks),max(marks),sum(marks))

# mylist =[1,2,3,1,6,1,8]
# print(mylist.count(1))

# print(mylist.index(8))

# a =[1,2]
# b =[3,4]
# a.extend(b)
# print(a)

#---------number function----------

#print(round(3.678,0))
#print(abs(-50))
#print(pow(3,4))
#print(divmod(10,3))
# print(sum[5,5,5],5)

#----------Practical function------

# product =[" mobile"," Laptop  ","tablet"]
# clean = [p.strip().title()for p in product]
# clean.sort()
# print(clean)

# email =["rohit@gmail.com","sneha@Yahoo.com"]
# domains =[mail[mail.find("@")+1:]for mail in email]
# print(domains)


mobiles =["9876435465","9988AB2211","12345"]
valid= [m for m in mobiles if m.isdigit() and len(m)==10]
print(valid)