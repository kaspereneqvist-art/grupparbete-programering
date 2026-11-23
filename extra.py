import random as rand
from time import sleep
import classes
import secret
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
            
# def print_slow(txt):
#     for x in txt:                     
#         print(x, end='', flush=True)  
#         sleep(0.3)
#     print()

def name():
    name = input("Please choose a name for your character: ")
    if name == "balls":
        secret.balls()
    else:
        print(f"Welcome {name}!")



    
def menu():
    while True:
        choise = input(" \nOpen next door (p) \nOpen inventory (i) \nWant do you want to do?--> ")
        if choise == "i":
            def inv():
                print("succses")          
            break
        elif choise == "p":
            door()
           
            break
        else:
            print("Try again")

def door():
    direction = input("Choose one of three doors you wish to enter. \nWalk left (a) \nWalk right (d) \nWalk forward (w) \nPick a door--> ")
    if direction == "a":
        direction = "left"
    elif direction == "d":
        direction = "right"
    elif direction == "w":
        direction = "forward"
    print(f"You choose to walk {direction}.")
    print(door_value())

def door_value():
    random_value = rand.randint(1, 3)
    if random_value == 1:
        print("Dörren hade en fälla bakom sig, du förlorar 1hp")
    elif random_value == 2:
        print("Grattis! Du hittade en kista!")
    elif random_value == 3:
        rand.randint(monster)
