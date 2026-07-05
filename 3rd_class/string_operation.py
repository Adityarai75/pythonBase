str ="aditya"
print(str[0])
print(str[0:5])#this 0 and other no use in this text is called index and is use for showing no of stored data 
print(str[0:6])
print(str[3:])
#to find the length of the string we can use the following function that is called len its give length to us
print(len(str))
#.....................<<<<<<<<<<<<<<<<strip>>>>>>>>>>>>>>>>>>>>>>........................................
x="this function strip is use to cut of remove space or other data according to user from side wise like trim in editing tools only side to side"
z="  python  "
t="python"
w="aditya is try to escape from jail"
print(z)
print(z.strip())
print(w.rstrip('from jail'))
print(t.strip('t'))
print(w.lstrip('aditya is'))
#................................<<<<<<<<<<<<<<<<<<<<split>>>>>>>>>>>>>>>>>>>>>>>>>>>>>............................
print(w.split())
print(w.split('to'))
print("\n")
e="my name is rohit"
print(e.split())
print(e.split('is'))
list=['sneha','aditya',5,6,'mudit']
list[1] = 'pankaj'
print(list)
list.insert(2,'apple')
print(list)
print('\n')
list3 = ['aditya' , 'vishal','sameer','pooja',4,5]
list4 = ['aditya' , 'vishal','sameer','pooja',4,5]
list3.insert(4,'sandeep')
list4.append('apple')
List2 = [2,5,'sandeep','rohit','syam',5,9]
List2[1]= 'mohit'
print(List2)
print(list3)
print(list4)
