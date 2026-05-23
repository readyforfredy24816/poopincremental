# upgrades.py
import pygame

class PUpgrade:
    def __init__(self, base_cost, growth, mode, value):
        self.base_cost = base_cost
        self.growth = growth
        self.mode = mode
        self.value = value
        self.level = 0

    def cost(self):
        return self.base_cost * (self.growth ** self.level)

    def buy(self, currency):
        if currency >= self.cost():
            currency -= self.cost()
            self.level += 1
            return True, currency
        return False, currency

    def get(self):
        if self.mode == "add":
            return 0 + self.value * self.level
        else:
            return 0 + self.value ** self.level
