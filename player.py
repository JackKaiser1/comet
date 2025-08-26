from roll import Roll

class Player:
    def __init__(self, stamina):
        self.__stamina = stamina 
        self.__inventory = []
        self.roll = Roll()

    def get_stamina(self):
        return self.__stamina 
    
    def get_inventory(self):
        print("------Inventory------")
        for dict in self.__inventory:
            for key, value in dict.items():
                print(f"{key}: {value}")

    def check_inventory(self, material, gather):
        for dict in self.__inventory:
            if material in dict:
                dict[material] += gather
                print(f"{gather} {material} added to inventory")
                return True
            # if material in dict == False:
            #     self.__inventory.append({material: gather})
            #     print(f"{gather} {material} added to inventory")
            #     return 
            
            

    def harvest(self, planet):
        mineral, scrap, plant = planet
        choice = str(input())
        gather_roll = self.roll.generate_num(10)

        if gather_roll > 0:
            if choice == "q":
                if self.check_inventory(mineral, gather_roll) == True:
                    return 
                self.__inventory.append({mineral: gather_roll})
                print(f"{gather_roll} {mineral} added to inventory")
                
            elif choice == "w":
                if self.check_inventory(scrap, gather_roll) == True:
                    return
                self.__inventory.append({scrap: gather_roll})
                print(f"{gather_roll} {scrap} added to inventory")
                
            elif choice == "e":
                if self.check_inventory(plant, gather_roll) == True:
                    return
                self.__inventory.append({plant: gather_roll})
                print(f"{gather_roll} {plant} added to inventory")
        else:
            print("Unsucessfully gathered material")

        


player = Player(100)
player.get_inventory()


