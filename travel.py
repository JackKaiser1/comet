import random
from planet import Planet
from roll import Roll

class Travel:
    def __init__(self):
        self.planet = Planet()
        self.roll = Roll()
    
    def explore(self):
        choice = str(input())
        roll = self.roll.generate_num(100)
        
        if roll < 10:
            print("You have encountered a new planet")
            print("would you like to land the ship?")
            new_choice = str(input())
            if new_choice == "y":
                print(self.planet.generate_planet())

        elif roll > 11 and roll < 20:
            print("''   '      '       ,      .")
        elif roll > 30 and roll < 45:
            print("   .     '      -        '  ")
