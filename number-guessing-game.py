import random

number = random.randint(1,10)
attempts = 0 

while True:
    guess = int(input("Guess a number between 1 and 10: "))
    attempts += 1

    if guess > number:
        print("Oops! Too high. Try again ... ")
    
    elif guess < number:
        print("Oops! Too low. Try again ...")

    else:
        print("WohoOO! It's a correct guess.")
        print("Your number of attempts:",attempts)
        break