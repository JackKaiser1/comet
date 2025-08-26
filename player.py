from roll import Roll

class Player:
    def __init__(self):
        self.stamina = 30
        self.__inventory = []
        self.on_planet = False
        self.roll = Roll()
        # self.travel = Travel()


    # def get_stamina(self):
    #     return self.stamina 
    
    def get_inventory(self):
        print("------Inventory------")
        print(f"Stamina: {self.stamina}")
        for dict in self.__inventory:
            for key, value in dict.items():
                print(f"{key}: {value}")

    def check_inventory(self, material, gather):
        for dict in self.__inventory:
            if material in dict:
                dict[material] += gather
                print()
                print(f"{gather} {material} added to inventory")
                return True
            # if material in dict == False:
            #     self.__inventory.append({material: gather})
            #     print(f"{gather} {material} added to inventory")
            #     return 
            
    def use_stamina(self, gather):
        stamina_use = gather * 2
        self.stamina -= stamina_use
        if self.stamina < 0:
            self.stamina = 0
        print(f"You now have {self.stamina} stamina")
        print()
            

    def harvest(self, planet):
        while True:
            if self.stamina <= 0:
                print()
                print("You are out of stamina.  Returning to space")
                self.stamina = 30
                break

            mineral, scrap, plant = planet
            choice = str(input())
            gather_roll = self.roll.generate_num(10)

            if gather_roll > 0:
                if choice == "q":
                    if self.check_inventory(mineral, gather_roll) == True:
                        pass
                    else:
                        self.__inventory.append({mineral: gather_roll})
                        print(f"{gather_roll} {mineral} added to inventory")
                    self.use_stamina(gather_roll)
                    
                elif choice == "w":
                    if self.check_inventory(scrap, gather_roll) == True:
                        pass
                    else:
                        self.__inventory.append({scrap: gather_roll})
                        print(f"{gather_roll} {scrap} added to inventory")
                    self.use_stamina(gather_roll)

                elif choice == "e":
                    if self.check_inventory(plant, gather_roll) == True:
                        pass
                    else:
                        self.__inventory.append({plant: gather_roll})
                        print(f"{gather_roll} {plant} added to inventory")
                    self.use_stamina(gather_roll)
            else:
                print("Unsucessfully gathered material")

        

        





