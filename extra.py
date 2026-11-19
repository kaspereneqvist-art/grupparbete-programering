import random as rand
title = """                                   
 ____          _      _____     _     _   _   
|    \ ___ ___| |_   |  |  |___|_|___| |_| |_ 
|  |  | .'|  _| '_|  |    -|   | | . |   |  _|
|____/|__,|_| |_,_|  |__|__|_|_|_|_  |_|_|_|  
                                 |___|         
"""
def The_title():
    print(title)
    



def start():
    while True:
        val = input("Click (y) to start the game: ")
        if val == "y":
            print("Game started")
            break
        else:
            print("Try again")

def name():
    name = input("Please choose a name for your character: ")
    print(f"Welcome {name}!")
    
def menu():
    choise = input("Want do you want to do? \nOpen next door (p) \nOpen inventory (i)")
    if choise == "i":
        def inv():
            print("succses")
    elif choise == "p":
        def door():
            door = input("Choose one of three doors you wish to enter. \nWalk left (a) \nWalk right (d) \nWalk forward (w) \nPick a door--> ")
            print(f"You choose to walk {door}.")
    else:
        print("Try again")

