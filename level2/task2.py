#Task: Number Guesser
import random

beg=int(input("Enter the beginning of the range:"))
end=int(input("Enter the end of the range:"))

number = random.randint(beg,end)

user=int(input(f"Enter your guess between {beg} to {end}:"))

for i in range(3):
    if user==number:
        print("Congratulations! Your guessed it right ")
        break
    elif user<number:
        print("Your guess is too low. Guess again!")
        user=int(input(f"Enter your guess between {beg} to {end}:"))
    else:
        print("Your guess is too high. guess again!")        
        user=int(input(f"Enter your guess between {beg} to {end}:"))


print("The correct number was:",number)
