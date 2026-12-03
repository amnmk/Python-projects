import random

'===Russian Roulette Simulator==='
print("Welcome to the Russian Roulette Simulator!")
print("Rules: \n -You have 6 chambers in your revolver, and one of them is loaded with a bullet.\
\n -You will take turns with the computer to pull the trigger.\
\n -If you pull the trigger and the bullet is in the chamber, you lose.")

for tries in range(3):
    answer = input("Do you want to play? (yes/no): ").lower().strip()

    if answer == "yes":
        chambers = [0, 0, 0, 0, 0, 1] 
        # 0 = empty chamber; 1 = loaded chamber
        random.shuffle(chambers)
        #RNG to shuffle the chambers randomly
    else:
        print("Maybe next time! Goodbye.")
        exit()
    for turn in range(6):
        if turn % 2 == 0:
            input("Your turn! Press Enter to pull the trigger...")
            if chambers[turn] == 1:
                print("Bang! You lose.")
                break
            else:
                print("Click! You're safe.")
        else:
            print("Computer's turn...")
            if chambers[turn] == 1:
                print("Bang! The computer loses. You win!")
                break
            else:
                print("Click! The computer is safe.")

# Code is made by @amnmk on GitHub. You can find the original code and more projects at https://GitHub.com/amnmk/Python-Projects