# Implementation of a CLI based version of Mastermind
import random


def mastermind():
    # Generate a random four-digit code
    code = ''.join(str(random.randint(1, 6)) for _ in range(4))

    for _ in range(10):
        # Get the user's guess
        guess = input("Enter your guess (four numbers from 1 to 6): ")

        # Check the guess
        correct_place = sum(x == y for x, y in zip(code, guess))
        correct_number = sum(min(code.count(d), guess.count(d)) for d in '123456') - correct_place

        # Print the result
        print("Correct place: ", correct_place)
        print("Correct number but wrong place: ", correct_number)

        if correct_place == 4:
            print("Congratulations, you win!")
            return

    print("Sorry, you lose. The correct code was: ", code)


if __name__ == '__main__':
    mastermind()
