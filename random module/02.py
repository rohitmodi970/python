# Function
import random

def try_again():
    # Random chooser
    words = ["ignore"]
    word_choice = random.choice(words)
    
    # Variables
    attempts = 0
    i = False
    g = False
    r = False
    game_over = False  # Introduce a variable to track game over
    
    # If the program chose a word, print it out with missing letters.
    # If the user gets the letters correct, change its variable to True and print it out.
    # Once all the letters are found, the player won
    if word_choice == "ignore":
        print(" ____ n o __ e")
        while attempts < 6 and not game_over:  # Check if the game is not over
            guess = input("\ntype the missing letter: ").lower()
            
            if guess == "i":
                i = True
                if g and r:
                    print("i g n o r e")
                    win = input(f"you won, you took {attempts} attempt(s), Do you want to play again? Yes or No: ").lower().capitalize()
                    if win == "Yes":
                        try_again()
                        return  # Exit the function to avoid further input prompts
                    elif win == "No":
                        print("Goodbye")
                        game_over = True  # Set game_over to True
                elif r:
                    print("i __ n o r e")
                elif g:
                    print("i g n o __ e")
                else:
                    print("i __n o__ e")
                
            elif guess == "g":
                g = True
                if i and r:
                    print("i g n o r e")
                    win = input(f"you won, you took {attempts} attempt(s), Do you want to play again? Yes or No: ").lower().capitalize()
                    if win == "Yes":
                        try_again()
                        return  # Exit the function to avoid further input prompts
                    elif win == "No":
                        print("Goodbye")
                        game_over = True  # Set game_over to True
                elif r:
                    print("__ g n o r e")
                elif i:
                    print("i g n o __ e")
                else:
                    print(" __g n o__ e")
                
            elif guess == "r":
                r = True
                if i and g:
                    print("i g n o r e")
                    win = input(f"you won, you took {attempts} attempt(s), Do you want to play again? Yes or No: ").lower().capitalize()
                    if win == "Yes":
                        try_again()
                        return  # Exit the function to avoid further input prompts
                    elif win == "No":
                        print("Goodbye")
                        game_over = True  # Set game_over to True
                elif g:
                    print("__ g n o r e")
                elif i:
                    print("i __ n o r e")
                else:
                    print(" ____ n o r e")
                
            else:
                print("Try Again")
                attempts += 1

        # If all of the player's attempts are lost, game over
        if attempts >= 6 and not game_over:  # Check if the game is not over
            game_over_input = input("Game Over. Do you want to play again? Yes or No: ").lower().capitalize()
            if game_over_input == "Yes":
                try_again()
            elif game_over_input == "No":
                print("Goodbye")

# Start the game
try_again()
