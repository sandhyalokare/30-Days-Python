import numpy as np

arr = np.array([10,20,30,40,50,60,70])
print(arr)

##-------indexing and sclicing
# print("Indexing")
# print(arr[1])
# print(arr[0:4])

## vectorized opertion
# print(arr +10)
# print(arr *2)
# print(arr ** 2)

##=====numpy function====
# print(arr.sum())
# print(arr.mean())
# print(arr.min(), arr.max())

##data cleaning example--

# data = np.array([10,-20,30,-40,50])
# clean = data[data>=15]
# print("cleaned :",clean)

# marks = np.array([80,90,-1,75,-1,60])
# marks[marks==-1]=marks[marks!=-1].mean()
# print("Filled missing :",marks)

cities = np.array(["  mumbai  ","PUNE","Delhi"," muMbaI"])
cities = np.char.strip(cities)
cities = np.char.title(cities)
print(cities)