# Nuber guessing game

from random import randint

print("---------------------------------------------------")
print("----- Welcome to the Number Guessing Game! -----")
print("---------------------------------------------------")
print("I'm thinking of a number between 1 and 100.")
print("\nPlease choose a dificulty Level: ")

def difficulty():
    easy = print("\nType 'easy' for 10 attempts.")
    medium = print("\nType 'medium' for 5 attempts.")
    hard = print("\nType 'hard' for 3 attempts.")

difficulty()

choice = input("Choose your dificulty (easy/medium/hard): ").lower()

while True:
    if choice == "easy":
        attempts = 10
        print("\nYou chose easy difficulty.")
        break
    elif choice == "medium":
        attempts = 5
        print("\nYou chose medium difficulty.")
        break
    elif choice == "hard":
        attempts = 3
        print("\nYou chose hard difficulty.")
        break
    else:
        print("Invalid choice. Please choose again.")
        choice = input("Choose your dificulty (easy/medium/hard): ").lower()


def guessing():
    global attempts
    number = randint(1, 100)

    print("\nComputer is guessing ...")
    print("\nNumbers between 1 and 100")

    while attempts > 0:
        print(f"\nYou have {attempts} attempts left")

        guess = input("\nEnter your guess of the number: ")

        while not guess.isdigit() or not 1 <= int(guess) <= 100:
            print("\nInvalid input. Please enter a number between 1 and 100.")
            guess = input("\nEnter your guess of the number: ")

        guess = int(guess)
        attempts -= 1

        if guess == number:
            print("\nCongrats!!! You guessed the number correctly!")
            break
        elif guess > number:
            print("\nYour guess is too high!")
        elif guess < number:
            print("\nYour guess is too low!")

    if guess != number and attempts == 0:
        print("\nYou ran out of attempts!")

    print(f"\nThe number was..... {number}")


def main():

    guessing()

    while True:
        again = input("\n Do you wanna play again? (y/n): ").lower()
        if again == "y":
            print(difficulty())
            guessing()
        elif again == "n":
            print("\nGOODBYE!")
            break
        else:
            print("\nEnter a valid operator! (y/n)")


main()
