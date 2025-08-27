class Ship:
    def __init__(self):
        self.fuel = 1000
        self.fuel_leaking = False
        self.fuel_use_decrease = False

    def use_fuel(self): 
        if self.fuel_use_decrease == True:
            self.fuel -= 2
        elif self.fuel_leaking == True:
            self.fuel -= 10
            return
        else:
            self.fuel -= 5

    def get_fuel(self):
        print("------Fuel Supply------")
        print(f"Fuel: {self.fuel}")
        print("-----------------------")

    def re_fuel(self):
        self.fuel = 1000
        
