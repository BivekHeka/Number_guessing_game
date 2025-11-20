import random

# Generate a random number between 1 and 100
number = random.randint(1, 100)

# Choose difficulty level
level = input("Choose your level (Easy, Medium, Hard): ").lower()

if level == "easy":
    attempts_left = 10
elif level == "medium":
    attempts_left = 7
elif level == "hard":
    attempts_left = 5
else:
    print("Oops! Invalid level selected. Please restart the game and choose Easy, Medium, or Hard.")
    exit()

print(f"\nI have selected a number between 1 and 100.")
print(f"You have {attempts_left} attempts to guess it. Good luck!\n")

while attempts_left > 0:
    guess = int(input("Enter your guess: "))
    difference = abs(number - guess)

    if guess == number:
        print(f"🎉 Amazing! You guessed the number {number} correctly!")
        break
    elif guess < number:
        if difference <= 5:
            print("🔹 Slightly low! You're really close!")
        else:
            print("🔹 Too low! Aim higher.")
    else:  # guess > number
        if difference <= 5:
            print("🔹 Slightly high! You're so close!")
        else:
            print("🔹 Too high! Try a lower number.")

    attempts_left -= 1
    if attempts_left > 0:
        print(f"💡 Attempts remaining: {attempts_left}\n")
    else:
        print(f"❌ Game Over! The number was {number}. Better luck next time!")
