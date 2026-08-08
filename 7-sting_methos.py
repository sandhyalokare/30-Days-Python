
# text1="     Hello sandhya    "

# Remove space 
# print(text1)
# print("Remove space:",text1.strip())

#covert to cqapital letter

# print("Convert capital:",text1.upper())
# print("Convert capital:",text1.upper().strip())

#proper case

# print("proper case:",text1.title().strip())
# print("proper case:",text1.lower().strip())

# #Replace
# text2="Hello python learners"
# print("Replace python word with sql::",text2.replace("python","sql"))



#count occurrence 
# print(text2)
# print("count of o:",text2.count("o"))

#check if text start with something

# print("Start with hello?",text2.startswith("Hello"))

#if only numbers are present in data
# mobile="2312435465"
# print("Is numeric:",mobile.isnumeric())

msg="welcome to python course"

# split sting into list of words

words=msg.split()
# print("split words:",words)

#join backwith hypen

# joined_text="-".join(words)
# print("Joined text:",joined_text)

# find the position 

# print("Index of P:",msg.find("p"))

# email="student@example.com"
# domain=email[email.find("@")+1:]
# print("Domain:",domain)

#clean a price

price_text="  price: ₹3500/-  "
clean_price= price_text.replace("price", "")\
                       .replace("₹", "")  \
                       .replace("/-","")\
                        .strip()

print("clean price:",clean_price)


                   

                     
