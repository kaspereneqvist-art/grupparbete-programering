
import random as rand
class Player:
    def __init__(self, health, strength, lvl, inv):
        self.inv = []
        self.hp = health
        self.strength = strength
        self.lvl = lvl


class Item:
    def __init__(self, name, strength_bonus):
        self.name = name
        self.strength = strength_bonus
        
class Monster:
    def __init__(self, name, strength):
        self.name = name
        self.strength = strength





