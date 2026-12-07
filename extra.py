import random as rand
from time import sleep
import classes



player = classes.Player([], 10, 1, 0)
all_monster = ["goblin", "dragon", "witch", "ogre", "elf"]
monster = classes.Monster(rand.choice(all_monster), rand.randint(1, 6))
random_name = [
    "percier", "sword of doom", "transistor", "strength gauntlent", "sentient sword", "zenith", "snowpercier"
]



def the_title():
    print(title)
title = """                                   
 ____          _      _____     _     _   _   
|      ___ ___| |_   |  |  |___|_|___| |_| |_ 
|  |  | .'|  _| '_|  |    -|   | | . |   |  _|
|____/|__,|_| |_,_|  |__|__|_|_|_|_  |_|_|_|  
                                 |___|         
"""

def start():
    while True:
        val = input("Click (y) to start the game: ")
        if val == "y":
            print("Game started")
            break
        else:
            print("Try again")
            
# def slowprint(text):
#     for letter in text:
#         print(letter, end="", flush=True)
#         time.sleep(0.05)


def name():
    while True:    
        player_name = input("Please choose a name for your character: ")    
        if not player_name.isalpha():
            print("Name must only include letters!")  
        elif len(player_name) >= 10:
            print("Name is to long")
        else:
            print(f"Welcome {player_name}!")
            print("=-=-=-=-=-=-=-=-=-=-=-=")
            menu()



def inv_add():
    global player
    new_item = classes.Item(rand.choice(random_name), rand.randint(1, 3))
    print(f"You found {new_item.name} in the chest!\nThe item strength is {new_item.strength}")
    if len(player.inv) >= 5:
        while True:
            print(f"this is your new item stats {new_item}")
            print(player.inv)
            if_add = input("Your inventory is full, would you like to switch one of you current items for this new one?\nYes (y)\nNo (n)\n-->")
            if if_add == "y":
                while True:
                    item_remove = input("what item would you replace, pick item 1 > 5-->")
                    if item_remove.isdigit and item_remove < 6 and item_remove > 0:
                        player.inv.pop(item_remove - 1)
                        player.inv.append(new_item)
                        print(player.inv)
                        break
                    else:
                        print("you need to pick a one of the items")
                break
            elif if_add == "n":
                print("you decided not to add the item")
                print("========================================")
                break
            else:
                print("Try again, only vaild answer:")
    else:
        player.inv.append(new_item)
        print(f"Current inventory: \n{player.inv}")

        
        

def inv_open():
    print("You opened inventory\nCurrent inventory:")
    print(player.inv)
    print("========================================")
    menu()
    
def menu():
    while True:
        choise = input("Open next door (p) \nOpen inventory (i) \nWant do you want to do?--> ")
        if choise == "i":
            inv_open()
        elif choise == "p":
            door()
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
    print("========================================")
    door_value()
    

    
def door_value():
    random_value = rand.randint(1, 3)
    while True:
        if random_value == 1:
            print("The door revealed a trap, you loose 1hp\n You have player.hp remaining")
            menu()
            break
        elif random_value == 2:
            print("Congrats!! You found a chest")
            open = input("Open chest (y)\nDon't open chest(n)\n--> ")
            while True:
                if open == "y":
                    inv_add()
                    break
                elif open == "n":
                    print("You left the chest untouched")
                    menu()
                    break
                else:
                    print("Try again..")
            break
        elif random_value == 3:
            print(f"You have encounterd a {monster.name}")
            fight()
            break
        else:
            print("Error, try again")



def fight():
    if player.strength > monster.strength:
        player.lvl += 1
        print(f"You defeated the {monster.name}, you have leveled up!\nYou are now level {player.lvl}")
    elif monster.strength > player.strength:
        player.hp -= 1
        print(f"You have been defeated by the {monster.name}, you lost 1 hp.\nYou are now level {player.lvl}")
    else:
        print(f"You and the {monster.name} are equal")
