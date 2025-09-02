
from planet import Planet
from roll import Roll
from player import Player
from ship import Ship
from fuel_station import FuelStation
from character import Character
from interaction_a import Interaction_a

class Travel:
    def __init__(self):
        self.planet = Planet()
        self.roll = Roll()
        self.player = Player()
        self.ship = Ship()
        self.fuel_station = FuelStation()
        self.interaction_a = Interaction_a()
        self.talk = False
        self.talked_once = False
    
    def explore(self):
        while True:
            choice = str(input())
            roll = self.roll.generate_num(100)

            if self.ship.fuel <= 250:
                if self.talked_once == False:
                    self.talk = True
                    self.talked_once = True
                

            if self.ship.fuel <= 0:
                print("""
        Ship is out of fuel""")
                print()
                break

            if choice == "i":
                self.player.get_inventory()
                self.ship.get_fuel()
            if choice == "c":
                self.player.craft(self.player.repair_recipe)
            if choice == "t":
                if self.player.check_for_item("Ship Repair Kit") == True and self.ship.fuel_leaking == True:
                    print("""
        Ship repaired!""")
                    self.player.use_repair_kit()
                    self.player.remove_from_inventory()
                    self.ship.fuel_leaking = False
            
            if roll < 5:
                self.planet_encounter()
            elif roll > 11 and roll < 20: 
                print("''   '      '       ,      .")
            elif roll > 30 and roll < 45: 
                print("   .     '      -        '  ")
            elif roll > 50 and roll < 65: 
                print(" .    +      ,    '            '")
            elif roll > 80 and roll < 85: 
                self.station_encounter()
            elif roll == 100:  
                self.asteroid_encounter()


            if self.player.on_planet == True:
                break

            self.ship.use_fuel()

    def shop(self):
        self.fuel_station.shop_menu()
        while True:
            choice = str(input())
            if choice == "q" and self.player.money >= 100:
                self.player.money -= 100
                self.ship.re_fuel()
                print("re-fueled ship!")
                break
            elif choice == "w" and self.player.money >= 30:
                self.player.money -= 30
                self.player.gather_increase = True
                self.player.gather_upgrade += 1
                print("Increased gather rate!")
                break
            elif choice == "e" and self.player.money >= 50:
                self.player.money -= 50
                self.player.money_increase = True
                self.player.money_upgrade += 1
                print("Increased money gain")
                break
            elif choice == "r" and self.player.money >= 100:
                self.player.money -= 100
                self.ship.fuel_use_decrease = True
                print("Fuel consumption decreased")
                break
            elif choice == "t":
                break
            else:
                print("You dont have the money for that")

    def planet_encounter(self):
        print("""
                #*##
               ###*##
               #*#### 
                #### """)

        new_choice = str(input())
        if new_choice == "q":
            if self.talk == False:
                self.player.on_planet = True
                self.player.harvest(self.planet.display_planet())
                self.player.on_planet = False
                self.explore()
            elif self.talk == True:
                self.interaction_choice()
                self.talk = False
                self.explore()


    def station_encounter(self):
            print("""
                _____
               |     |
               |  *** |
               |     |  
                -----   """)

            new_choice = str(input())
            if new_choice == "q":
                self.player.on_planet = True
                self.player.sell()
                self.player.on_planet = False
                self.explore()
            elif new_choice == "w":
                self.player.on_planet = True
                self.shop()
                self.player.on_planet = False
                self.explore()

    def asteroid_encounter(self):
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
                
    def interaction_choice(self):
        print()
        print("*You see an old man leaning on a rock, would you like to interact?*")
        print()
        print("q: Yes")
        print("w: No")
        while True:
            choice = str(input())
            if choice == "q":
                self.interaction_a.talk1()
                break
            elif choice == "w":
                self.talk = False
                self.explore()
                break
            else:
                print("enter either q or w")

