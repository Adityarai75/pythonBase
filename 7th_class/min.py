
print("""
                            ^~^  ,                  
                           ('Y') )                  
                           /   \/  min number  __QQ 
                          (\|||/)             (_)_">
                                             /      """)
listnumber = input("please enter the no.(within 0 - 999 thanku) :-").split()
for n in range(0,len(listnumber)):
    listnumber[n] = int(listnumber[n])
min=999
for number in listnumber:
    if number<min:
        min=number
print(f"the sma number is {min}")