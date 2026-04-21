import random

def genNum(x, y):
    return random.randint(x, y)

def chooseDifficulty():
    print("Choose a difficulty level:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    while True:
        choice = input("Enter your choice (1/ 2/ 3): ")
        if choice == '1':
            return 10
        elif choice == '2':
            return 50
        elif choice == '3':
            return 100
        else:
            print("Invalid choice. Medium Selected by default.")
            return 50


def playGame():
    max_num = chooseDifficulty()
    num = genNum(1, max_num)
    print(f"I have generated a number between 1 and {max_num}. Can you guess it?")
    guesses = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            guesses += 1

            if guess < num:
                print("Too low! Guess Higher")
            elif guess > num:
                print("Too high! Guess Lower")
            else:
                print(f"Congratulations! You've guessed the number {num} in {guesses} guesses!")
                return guesses
            
        except ValueError:
            print("Invalid input. Please enter a number.")



def main():
    print("Welcome to the Number Guessing Game!")
    best_score = None
    while True:
        attempts = playGame()
        
        if best_score == None or attempts < best_score:
            best_score = attempts
        print(f"Your best score is: {best_score} guesses.")
        
        play_again = input("Do you want to play again? (yes/ no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
