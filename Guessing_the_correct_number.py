import random
print("Welcome to the guessing number game.We have a number that you will guess.")
print("The number is between 1 and 50.")
print("You have given only 10 attempts.")
winning_number=random.randint(1,50)
attempts=10
while attempts>0:
    user_input=int(input('Guess the number: '))
    attempts-=1
    if user_input==winning_number:
        print("Congrats your guess is correct!")
        print(f"The secret number was {winning_number}. Game over!!")
        break
    elif user_input>winning_number:
        print("Your attempt is wrong! Try lower.")
    elif user_input<winning_number:
        print("You attempt is wrong! Try higher.")
    print(f"You have only {attempts} left.")
else:
    print("Bad  luck! You couldn't guess.")
    print(f"The secret number was {winning_number}. Game over!!")