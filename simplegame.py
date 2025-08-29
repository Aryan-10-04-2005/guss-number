import random

secret_number = random.randint(1,10)
attempts = 0

print("Welcom to guess the number game!")
print("I am thinking of a number between 1 and 10.")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == secret_number:
        print(f"Correct! you guessed it in {attempts} tries.")
        break
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")        