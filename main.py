import random
from colorama import Fore, Style

def number_guessing_game():
    print(Fore.CYAN + "Welcome to the Number Guessing Game!" + Style.RESET_ALL)

    # Select difficulty
    print("Choose difficulty: 1. Easy 2. Medium 3. Hard")
    level = input("Enter 1, 2, or 3: ")
    if level == "1":
        max_number = 50
    elif level == "3":
        max_number = 200
    else:
        max_number = 100

    # Load high score
    try:
        with open("highscore.txt", "r") as f:
            highscore = int(f.read())
    except:
        highscore = None

    number = random.randint(1, max_number)
    attempts = 0
    guess = 0

    print(Fore.YELLOW + f"Guess the number between 1 and {max_number}!" + Style.RESET_ALL)

    while guess != number:
        try:
            guess = int(input("Your guess: "))
            attempts += 1
            if guess < number:
                print(Fore.RED + "Too low!" + Style.RESET_ALL)
            elif guess > number:
                print(Fore.RED + "Too high!" + Style.RESET_ALL)
            else:
                print(Fore.GREEN + f"🎉 Correct! You guessed it in {attempts} attempts." + Style.RESET_ALL)
                
                # Update high score
                if highscore is None or attempts < highscore:
                    with open("highscore.txt", "w") as f:
                        f.write(str(attempts))
                    print(Fore.MAGENTA + "🏆 New High Score!" + Style.RESET_ALL)
                else:
                    print(Fore.BLUE + f"High Score: {highscore} attempts" + Style.RESET_ALL)
        except ValueError:
            print(Fore.RED + "Please enter a valid number." + Style.RESET_ALL)

    # Replay option
    replay = input("Do you want to play again? (y/n): ").lower()
    if replay == "y":
        number_guessing_game()
    else:
        print(Fore.CYAN + "Thanks for playing!" + Style.RESET_ALL)

if __name__ == "__main__":
    number_guessing_game()