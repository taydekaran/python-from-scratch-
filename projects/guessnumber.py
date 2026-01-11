import random

randomNumber = random.randint(1,100)

while True:
    userGuess = int(input("Enter your guess (1-100): or quit: "))
    if userGuess == "quit":
        print("game over")
        break
    elif userGuess == randomNumber :
        print("Congratulations! You've guessed the number.")
        break
    elif userGuess < randomNumber:
        print("Too small! Try again.")
    elif userGuess > randomNumber:
        print("Too big! Try again.")
    
