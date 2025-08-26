class Ship:
    def __init__(self):
        self.fuel = 1000
        self.fuel_leaking = False

    def use_fuel(self): 
        if self.fuel_leaking == True:
            self.fuel -= 10
            return
        else:
            self.fuel -= 5

    def get_fuel(self):
        print("------Fuel Supply------")
        print(f"Fuel: {self.fuel}")
        print("-----------------------")

        
