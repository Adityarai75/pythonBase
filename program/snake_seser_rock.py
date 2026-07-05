import random
rock = ("""
    ___
---'   __)
      (___)
      (___)
      (__)
---._(__)
""")


paper = ("""
     ___
---'    _)_
           __)
          ___)
         ___)
---.____)
""")


Scissors = ("""
    ___
---'   _)_
          __)
       ____)
      (__)
---._(__)
""")

game_list=[rock,paper,Scissors]
user_input= int(input("Please Enter your chooes as 0 for Rock, 1 for paper and 2 for Scissors\n"))

if user_input >= 3 or user_input < 0:
   print("You have entered invalid number , You Losed")
   

else:
   print(f"you have chooen {game_list[user_input]}")
   
   computer_input = random.randint(0,2)
   print(f"Computer have chooen {game_list[computer_input]}")



   if user_input == 0 and computer_input == 2:
    print("You Win")
   elif computer_input > user_input:
    print("You lose")
   elif user_input > computer_input:
    print("You Win")
   elif user_input == computer_input:
    print("Match Draw")