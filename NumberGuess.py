import random

number_to_guess = random.randint(1, 100)
guessed = False

print("Guess the number between 1 and 100.")

while not guessed:
    user_guess = int(input("Enter your guess: "))
    if user_guess < number_to_guess:
        print("Too low!")
    elif user_guess > number_to_guess:
        print("Too high!")
    else:
        print("Congratulations! You guessed it!")
        guessed = True
