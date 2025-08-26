import random
from planet import Planet
from roll import Roll
from player import Player

class Travel:
    def __init__(self):
        self.planet = Planet()
        self.roll = Roll()
        self.player = Player(200)
    
    def explore(self):
        choice = str(input())
        roll = self.roll.generate_num(100)
        
        if choice == "i":
            self.player.get_inventory()
        
        if roll < 10:

            print("""
            #*##
           ###*##
           #*#### 
            #### """)

            new_choice = str(input())
            if new_choice == "q":
                # self.planet.display_planet()
                self.player.harvest(self.planet.display_planet())

        elif roll > 11 and roll < 20: print("''   '      '       ,      .")
        elif roll > 30 and roll < 45: print("   .     '      -        '  ")
        elif roll > 50 and roll < 65: print(" .    +      ,    '            '")

