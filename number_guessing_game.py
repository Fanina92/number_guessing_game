import art
import random
print(art.Fatemeh_logo)
print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
Answer = random.randint(1, 100)
difficulty = input("Choose a difficulty level: type 'easy' or 'hard': \n")
guess = 0
if difficulty == "easy":
    guess = 10
elif difficulty == "hard":
    guess = 5
else:
    print("Sorry, I don't understand that difficulty. Please try again.")
print(f"You have {guess} attempts!")
def guess_game(Answer,n):
    while n > 0:
        trial = int(input("Guess a number: "))
        if trial > Answer:
            print("Too high.")
        elif trial < Answer:
            print("Too Low.")
        else:
            print(f"You guessed the number between 1 and 100 in {guess - n + 1} attempt.")
            return trial
            n = 0
        n = n - 1
        print(f"You have {n} attempts left!")
trial = guess_game(Answer,guess)
if trial == Answer:
    print(f"You won. The answer was {Answer}!\nRefresh if you'd like to play again.")
else:
    print("You've run out of guesses. Refresh the page to run again.")