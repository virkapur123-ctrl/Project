import random

print("🎲 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100...")

number = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Make a guess: "))
    attempts += 1

    if guess < number:
        print("Too low! 📉 Try again.")
    elif guess > number:
        print("Too high! 📈 Try again.")
    else:
        print(f"🎉 Correct! You guessed the number in {attempts} tries!")
        break
