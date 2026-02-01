#Task: Guessing Game

import random

number = random.randint(1,100)

user=int(input("Enter your guess between 1 to 100:"))

if user==number:
    print("Congratulations! Your guessed it right the number is", number)
elif user<number:
    print("Your guess is too low. Guess again!")
else:
    print("Your guess is too high. guess again!")        

print("The correct number was:",number)
