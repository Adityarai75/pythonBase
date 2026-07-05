num = [10,29,39,40]
it = iter(num)
print(next(it))
print(next(it))
print(next(it))
print(next(it))

def showref(x):
    print("id inside func",id(x))
    
num =10;
print("id outside func:",id(num))
showref(num);