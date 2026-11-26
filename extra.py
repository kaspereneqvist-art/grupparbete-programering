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
    player_name = input("Please choose a name for your character: ")

    player = classes.Player(
        player_name, 10, 3, 1
    )
    print(f"Welcome {player.name}!")
    return player

def inv_add(add):
    inv_list = []  
    inv_list.append(add)
    return inv_list
+
def inv_use():
    
                          
def menu():
    while True:
        choise = input(" \nOpen next door (p) \nOpen inventory (i) \nWant do you want to do?--> ")
        if choise == "i":
            inv_use()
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
    else:
        print("Invalid choice!")
        return
    print(f"You choose to walk {direction}.")
    print(door_value())
    
def open_chest():
    item = rand.choice(["heal_potion", "strenght_potion", "nothing"])
    print(f"You found {item} in the chest.")
    if item in (["heal_potion", "strenght_potion"]):
        Use = input("Use item (y)\nStore item (s)\n--> ")
        if Use == "y":
            print(f"You used {item}")
        elif Use == "s":
            print(f"You stored {item} in your inventory")
            inv_add(item)

def door_value(player):
    random_value = rand.randint(1, 3)
    while True:
        if random_value == 1:
            print("The door revealed a trap, you loose 1hp")
            break
        elif random_value == 2:
            print("Congrats!! You found a chest")
            Open = input("Open chest (y)\nDon't open chest(n)\n--> ")
            if Open == "y":
                open_chest()
            elif open == "n":
                print("You left the chest untouched")
                break
            else:
                print("Try again..")
        elif random_value == 3:
            the_monster = rand.choice(classes.all_monster)
            print(f"You encountered a {the_monster.name}!")
            fight(player, the_monster)
            
def fight(player,monster):
    while True:
        print(f"A {monster.name} attacked you!")
        
        player.hp -= monster.strength

        print(f"the {monster.name} dealt {monster.strength} damage!")
        print(f"you have {player.hp} left")

        if player.hp <= 0:
            print("GAME OVER!")
def 