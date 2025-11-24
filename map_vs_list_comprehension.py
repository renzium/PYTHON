# Map
def square(x): 
    return  x * x

data = [2,3,5,7,11,13,17,19,23,29,31]
newdata = map(square, data)
print(newdata)

for x in newdata: 
    print(x, end = " ")


list = [x * x for x in data]

print(list)
