import random as rand
import time
import builtins
from time import sleep
import classes



player = classes.Player([], 10, 3, 0)
all_monster = ["Goblin", "Dragon", "Witch", "Ogre", "Elf", "Troll", "Demon", "Vampire", "Zombie", "Skeleton", "Werewolf", "Mimic", "Bandit"]

random_name = [
    "Piercer", "Sword of doom", "Transistor", "Strength gauntlent", "Sentient sword", "Zenith", "Snowpercier", "Iron fang", "Frostbite", "Voidwalker", "Suspiciously Sharp Spoon", "Venomstrike", "Crimson eclipse", "Bloodthorn", "Bonecutter"
]



def the_title():
    builtins.print(title)
title = r"""                                   
 ____          _      _____     _     _   _   
|    \ ___ ___| |_   |  |  |___|_|___| |_| |_ 
|  |  | .'|  _| '_|  |    -|   | | . |   |  _|
|____/|__,|_| |_,_|  |__|__|_|_|_|_  |_|_|_|  
                                 |___|         
"""

def start():
    while True:
        val = input("Click (y) to start the game: ").lower()
        if val == "y":
            print("Game started")
            name()
        else:
            print("Try again")
def slowprint(text, end="\n", delay=0.03):
    for letter in str(text):
        builtins.print(letter, end="", flush=True)
        time.sleep(delay)
    builtins.print(end=end)

def slowinput(text):
    slowprint(text, end="")
    return builtins.input()

print = slowprint
input = slowinput

def name():
    while True:    
        player_name = input("Please choose a name for your character: ").lower()  
        if not player_name.isalpha():
            print("Name must only include letters!")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")  
        elif len(player_name) >= 10:
            print("Name is to long")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
        else:
            print(f"Welcome {player_name}!")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
            menu()

def player_inv_print():
    print("=-=-=-=-=-=-=-=-=-=-=-=-=")
    if len(player.inv) == 0:
        print("Your inventory is empty!")
    else: 
        print("Current inventory:")
        for nummer, item in enumerate(player.inv, start=1):
            print(f"{nummer}. {item.name} -- (Strength: {item.strength})")
    print("=-=-=-=-=-=-=-=-=-=-=-=-=")
    
def inv_add():
    new_item = classes.Item(rand.choice(random_name), rand.randint(1, 3))
    print(f"You found {new_item.name} in the chest!\nThe item strength is {new_item.strength}")
    if len(player.inv) >= 5:
        while True:
            player_inv_print()
            if_add = input("Your inventory is full, would you like to switch one of you current items for this new one?\nYes - (y)\nNo - (n)\n--> ").lower()
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
            if if_add == "y":
                while True:
                    item_remove = input("What item would you like to replace, pick item 1 > 5--> ")
                    if item_remove.isdigit() and 0 < int(item_remove) <6:
                        number = int(item_remove) - 1
                        player.strength -= player.inv[number].strength
                        player.inv.pop(int(item_remove) - 1)
                        player.inv.insert(number, new_item)
                        player.strength += new_item.strength
                        player_inv_print()
                        break
                    else:
                        print("you need to pick a one of the items")
                        print("=-=-=-=-=-=-=-=-=-=-=-=-=")
                break
            elif if_add == "n":
                print("you decided not to add the item")
                print("=-=-=-=-=-=-=-=-=-=-=-=-=")
                break
            else:
                print("Try again, only vaild answer:")
    else:
        player.inv.append(new_item)
        player.strength += new_item.strength
        player_inv_print()



    

def inv_open():
    print("You opened inventory")
    player_inv_print()
    
    
def menu():
    while True:
        choice = input("Open next door (p) \nOpen inventory (i) \nCheck player stats (s) \n=-=-=-=-=-=-=-=-=-=-=-=-= \nWant would you like to do? --> ").lower()
        if choice == "i":
            inv_open()
        elif choice == "p":
            door()
        elif choice == "s":
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
            print(f"Player stats: \nPlayer hp: {player.hp} \nPlayer strength: {player.strength} \nPlayer lvl: {player.lvl}")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
        else:
            print("Try again...")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")

def door():
    while True:    
        direction = input("Choose one of three doors you wish to enter. \n=-=-=-=-=-=-=-=-=-=-=-=-= \nWalk left (a) \nWalk right (d) \nWalk forward (w) \nPick a door--> ").lower()
        print("=-=-=-=-=-=-=-=-=-=-=-=-=")
        if direction == "a":
            direction = "left"
            break
        elif direction == "d":
            direction = "right"
            break
        elif direction == "w":
            direction = "forward"
            break
        else:
            print("Invalid choice!")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")   
    print(f"You choose to walk {direction}.")
    print("=-=-=-=-=-=-=-=-=-=-=-=-=")
    door_value()
    

    
def door_value():
    random_value = rand.randint(1, 6)
    while True:
        if random_value == 1:
            player.hp -= 1
            print(f"The door revealed a trap, you loose 1hp \nYou have {player.hp} hp remaining")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
            lose()
            break
        elif random_value >= 5:
            print("Congrats!! You found a chest")
            while True:
                open_chest = input("Open chest (y)\nDon't open chest(n)\n--> ").lower()
                if open_chest == "y":
                    inv_add()
                    break
                elif open_chest == "n":
                    print("You left the chest untouched")
                    print("=-=-=-=-=-=-=-=-=-=-=-=-=")
                    menu()
                else:
                    print("Try again..")
            break
        elif random_value >=2:
            fight()
            break
        else:
            print("Error, try again")



def fight():
    monster = classes.Monster(rand.choice(all_monster), rand.randint(1, 6) + player.lvl)
    while True:
        print(f"You have encountered a {monster.name}!!!")
        battle = input(f"Fight {monster.name} (f) --> ").lower()
        if battle == "f":
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
            print(f"Your strength is {player.strength}")
            print(f"The {monster.name} strength is {monster.strength}")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=")
            if player.strength > monster.strength:
                player.lvl += 1
                print(f"You defeated the {monster.name}, you have leveled up!\nYou are now level {player.lvl}")
                print("=-=-=-=-=-=-=-=-=-=-=-=-=")
                win()
            elif monster.strength > player.strength:
                player.hp -= 1
                print(f"You have been defeated by the {monster.name}, you lost 1 hp.")
                print(f"Current hp: {player.hp}")
                print("=-=-=-=-=-=-=-=-=-=-=-=-=")
                lose()
            else:
                print(f"You and the {monster.name} have tied")
                print("=-=-=-=-=-=-=-=-=-=-=-=-=")
                menu()
            break
        else:
            print("Thats not right...")

def win():
    if player.lvl == 10:
        print("Congratulations! You have reached level 10!")
        print("You have won the game!")
        print("=-=-=-=-=-=-=-=-=-=-=-=-=")
        exit()  
    

def lose():
    if player.hp == 0:
        print("You have lost all your hp!")
        print("Game over!")
        print("=-=-=-=-=-=-=-=-=-=-=-=-=")
        exit()
    
