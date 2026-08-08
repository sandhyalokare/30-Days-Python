## file handling

##1) Reading full file

# with open("sample.txt","r") as f:
#     print(f.read())

##2) read line by line

# with open("sample.txt","r") as f:
#     for line in f:
#         print(line.strip().title())


## 3) writting 

# with open("notes.txt","w") as f:
#     f.write("day 20 - file handling\n")
#     f.write("Learning read and write ")

# with open("notes.txt","r") as f:
#     print(f.read())    

## 4)Appending

# with open("notes.txt","a") as f:
#     f.write("\nappending new line.\n")


#-------------
## 5) cleaning data in file

# cleaned=[]
# with open("sample.txt","r") as f:
#     for line in f:
#         cleaned.append(line.strip().title())

# with open("clean_output.txt","w") as f:
#     for text in cleaned:
#         f.write(text + "\n")


## 6) counting lines

count= 0
with open("sample.txt","r") as f:
    for _ in f:
        count +=1
print("total lines:",count)