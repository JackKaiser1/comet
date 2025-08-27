
from planet import Planet
from roll import Roll
from player import Player
from ship import Ship
from fuel_station import FuelStation

class Travel:
    def __init__(self):
        self.planet = Planet()
        self.roll = Roll()
        self.player = Player()
        self.ship = Ship()
        self.fuel_station = FuelStation()
    
    def explore(self):
        while True:
            if self.ship.fuel <= 0:
                print("""
        Ship is out of fuel""")
                break

            choice = str(input())
            roll = self.roll.generate_num(100)
            
            if choice == "i":
                self.player.get_inventory()
                self.ship.get_fuel()

            if choice == "c":
                self.player.craft(self.player.repair_recipe)
            
            if roll < 8:
                print("""
                #*##
               ###*##
               #*#### 
                #### """)

                new_choice = str(input())
                if new_choice == "q":
                    self.player.on_planet = True
                    self.player.harvest(self.planet.display_planet())
                    self.player.on_planet = False
                    self.explore()

            elif roll > 11 and roll < 20: print("''   '      '       ,      .")
            elif roll > 30 and roll < 45: print("   .     '      -        '  ")
            elif roll > 50 and roll < 65: print(" .    +      ,    '            '")
            elif roll > 80 and roll < 89:
                print("""
                _____
               |     |
               |  *** |
               |     |  
                -----   """)

                new_choice = str(input())
                if new_choice == "q":
                    self.player.on_planet = True
                    self.player.shop()
                    self.player.on_planet = False
                    self.explore()

            elif roll == 100:
                self.ship.fuel_leaking = True
                print("""
                ^ - , > ' 
            -   +  .   <  . 
              -   +   ,   <  >
                .  :    ,   . """)
                print("""
        Asteroid belt!
                      
        Ship is leaking fuel!""")
                if self.player.check_for_item("Ship Repair Kit") == True:
                    print("""
        t to use ship repair kit""")
                    new_choice = str(input())   
                    if new_choice == "t":
                        self.player.use_repair_kit()
                        self.player.remove_from_inventory()
                        self.ship.fuel_leaking = False
                        print("""
        repaired ship""")


            if self.player.on_planet == True:
                break

            self.ship.use_fuel()


