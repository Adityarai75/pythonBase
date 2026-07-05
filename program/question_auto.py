import random
questions = ['who is the programer of this program','who is tech the programer this program','who is the pm of india','who win this yeat ipl 2023']
answer = ['aditya','sandeep','modi','CSK']
print ("question and answer the quiz")
def start():
            user=input("choose 1 for next question or choose 0 for exit\n")
            choice=int(user)
            time=0
            if choice==1:
                lives=4
                while lives>0:
                    attemp = 0
                    erroratt= 0
                    choosenindx=random.randint(0,len(questions)-1)
                    choosen_question=questions[choosenindx]
                    choosen_answer=answer[choosenindx]
                    print(f"question:-{choosen_question}")
                    ans=input("give your answer here:-")
                    if ans==choosen_answer:
                        print("your answer is true you win the game")
                        attemp+=1
                    else:
                        print("give ans is false you loose the game")
                        lives-=1
                        erroratt+=1
                        if lives==0:
                            print("you run out of lives\n")
                            con=input("choose yes/no yes for continue the quiz and no for end:::--")
                            if con=='yes':
                                 time+=1
                                 start()
                            else:
                                 print("gameover")
                                 at=int(attemp)
                                 tt=int(erroratt)
                                 total=(at+tt)
                                 score=at+'/'+total
                                 print(f"score:-{score}")
                        else:
                            print(f"you have {lives} remaining::::::")
                            want=input("to continue type 1 for end type 0:::-")
                            if want==0:
                                 break
                            else:
                                 continue
                                
            elif choice==0 :
                print("quiz is over your score is :-")
                score=time
                print(score)

start()

'''
user=input("choose 1 for next question or choose 0 for exit\n")
choice=int(user)
attemp = 0
erroratt= 0
if choice==1 :
    for i in questions:
        print(i)
        break
    ans=input("enter your answer here: ")
    for j in answer:
        if ans == j:
            print("true")
            attemp+=1
        else:
            print("false")
            erroratt+=1
        break
elif choice==0 :
    print("quiz is over your score is :-")
    total=attemp+erroratt
    score=attemp+'/'+total
    print(score)'''

 