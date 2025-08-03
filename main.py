import random

top_of_range = input("Type a number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print("Please type a number larger than 0!")
        quit()

random_number = random.randint(0, top_of_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("Guess the number: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Please type a number!")
        continue

    if user_guess == random_number:
        print("Congratulations you got the number!")
        break

    if user_guess > random_number:
        print("You're above the number!")
    else:
        print("You're under the number!")

print(f"You got it in {guesses} guesses!")