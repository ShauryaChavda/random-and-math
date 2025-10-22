import random
while True:
    uc=input("choose one rock/paper/scissors   ")
    pact= ["rock","paper","scissors"]
    cact=random.choice(pact)
    print("you chose",uc,"computer chose",cact)
    if uc==cact:
        print("both players selected",uc,"it is a tie")
    elif uc=="rock":
        if cact=="scissors":
            print("Rock breaks scissors! You win!!!")
        else:
            print("paper covers rock. you lose...")
    elif uc=="paper":
        if cact=="rock":
            print("paper covers rock! you win!!!")
        else:
            print("paper cuts scissors. you lose...")
    elif uc == "scissors":
        if cact=="paper":
            print("scissors cut paper!You win!!!")
        else:
            print("rock breaks scissors.You lose...")
    playagain=input("do you want to play again: yes/no   ")
    if playagain !="yes":
        break