'''
cases:
A-Rock
Rock-Rock=tie
Rock-paper=paper win
Rock-scissor=Rock win

B-Paper
paper-paper=tie
paper-Rock=paper win
paper-scissor=scissor win

c-scissor
scissor-scissor=tie
scissor-paper=scissor win
scissor-rock=rock win
'''
import random
item_list=["rock","paper","scissor"]
user_choice=input("enter your move= rock,paper,scissor: ")
computer_choice=(item_list)
print(f"user choice={user_choice},computer choice ={computer_choice}")
if user_choice==computer_choice:
    print("Both choose same: mathch tie")
elif user_choice=="rock":
    if computer_choice=="paper":
        print("peper covers rock= computer win ")
    else:
        print("rock smashes scissors = you win")
elif user_choice=="paper":
    if computer_choice=="rock":
        print("you win")
    else:
        print("scissor cuts paper,computer win")
elif user_choice=="scissor":
    if computer_choice=="rock":
        print("computr win")
    else:
        print("scissor cuts paper,you win")
