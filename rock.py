import random

user_choice=input("enter rock,paper,or scissor").lower
computer_choice=input(['rock','paper','scissor'])

print("computer choice",computer_choice)

if user_choice == computer_choice:
    print("this is true")
elif (user_choice == 'rock' and computer_choice == 'scissors') or \
     (user_choice == 'paper' and computer_choice == 'rock') or \
     (user_choice == 'scissors' and computer_choice == 'paper'):
    print("You win!")
else:
    print("you lose")