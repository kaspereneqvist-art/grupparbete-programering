
class Player:
    def __init__(self, inv, health, strength_bonus, lvl):
        self.inv = []
        self.hp = health
        self.strength = strength_bonus
        self.lvl = lvl


class Item:
    def __init__(self, name, strength_bonus):
        self.name = name
        self.strength = strength_bonus
        
class Monster:
    def __init__(self, name, strength):
        self.name = name
        self.strength = strength