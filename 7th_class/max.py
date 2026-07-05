print("""
                            ^~^  ,                  
                           ('Y') )                  
                           /   \/  max number  __QQ 
                          (\|||/)             (_)_">
                                             /      """)

listnumber = input("please enter the no. :-").split()
for n in range(0,len(listnumber)):
    listnumber[n] = int(listnumber[n])
max=0 
for number in listnumber:
    if number>max:
        max=number
print(f"the largest number is {max}")