from functools import reduce
li = [1,2,3,4]
total = reduce(lambda x,y : x+y,li)
print(total)
a =[1,2,3,4,5,6,7]
ap = list(map(lambda x:x*2,a))
print(ap)