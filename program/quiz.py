import random

question_list = [
    'The atomic number for lithium is 17',
    'A cross between a horse and a zebra is called a Hobra',
    'The black box in a plane is black',
    'Alliumphobia is a fear of garlic',
    'Prince Harry is taller than Prince William',
    'The star sign Aquarius is represented by a tiger',
    'Meryl Streep has won two Academy Awards',
    'Marrakesh is the capital of Morocco',
    'Idina Menzel sings "Let it Go" 20 times in the song from Frozen',
    'The unicorn is the national animal of Scotland'
]
answer_list = ['False', 'False', 'False', 'True', 'False', 'False', 'False', 'False', 'False', 'True']

def start():
    print("Welcome to the quiz game!!!")
    print("Answer the question with 'True' or 'False'.")
    lives = 3

    while lives > 0:
        chosen_index = random.randint(0, len(question_list) - 1)
        chosen_question = question_list[chosen_index]
        chosen_answer = answer_list[chosen_index]

        print(f"Question: {chosen_question}")
        user_answer = input("Enter your answer (True/False): ")

        if user_answer.lower() == chosen_answer.lower():
            print("You have won the game!!!")
        else:
            lives -= 1
            print("Incorrect answer!")
            if lives == 0:
                print("Game over! You have run out of lives.")
            else:
                print(f"You have {lives} lives remaining.")

        play_again = input("Do you want to play again? (yes/no): ")
        if play_again.lower() != 'yes':
            break

    print("You have quit the game. Thanks for playing!")

start()