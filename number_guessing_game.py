import random
target=random.randint(1, 100)
print("---Welcome to a world of guessing numbers---")

while True:
    num=int(input("guess any number from 1-100"))
    if(target == num):
        print("congratulations!!!!!you successfully guess the correct number")
        break
    elif(target < num):
        print("your guess is very big guess smaller number...")
    else:
        print("your guess is very small guess bigger number...")



print("----GAME OVER----")
print("bye bye <3")
print("Developed by Saeeda Ahmed")









