import random
playing = True
num=random.randint(10,20)
while playing:
    g=int(input("please guess a number through 10 and 20"))
    if num==g:
        print("You win the game!!!")
        break
    else:
        print("your guess is wrong... try again")