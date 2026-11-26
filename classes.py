import extra
class Player:
    def __init__(self, name, hp, strength, lvl,):
        self.name = name
        self.hp = hp
        self.strength = strength
        self.lvl = lvl




class Item:
    def __init__(self, name, strength):
        self.name = name
        self.strength = strength

heal_potion = item("heal_potion")




class Monster:
    def __init__(self, name, strength, hp):
        self.name = name
        self.strength = strength
        self.hp = hp

goblin = Monster("goblin", 1, 1)
dragon = Monster("dragon", 6, 5)
witch = Monster("witch", 2, 2)
ogre = Monster("ogre", 4, 3)
elf = Monster("elf" , 3, 2)

all_monster = [
    goblin, dragon, witch, ogre, elf
]

