
def reset():
    att=0
    rrr=0
    user=input("enter the no.")
    v=int(user)
    run=3
    while run>0:
        choice=v    
        if choice==1 :
            print("you are winner")
            att+=1
            run-=1
        else :
            print("get lost")
            rrr+=1
            print (rrr)
            run-=1
reset()

