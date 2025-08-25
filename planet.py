import random
from roll import Roll

class Planet:
    def __init__(self):
        self.terrain_options = ["rocky", "swampy", "snowy", "desert", "lush"]
        self.color_options = ["brown", "green", "purple", "orange", "red"]
        self.flora_options = ["overgrown", "sparse", "enourmous", "poisonous", "human-like"]
        self.opening_options = ["You find yourself on a", "You land on a", "You gaze across a", "You step foot on a"]

        self.roll = Roll()
    
    def generate_planet(self) -> str:
        return (f"""
        {self.opening_options[self.roll.generate_num(3)]} 
        {self.color_options[self.roll.generate_num(4)]} planet with a
        {self.terrain_options[self.roll.generate_num(4)]} terrain and 
        {self.flora_options[self.roll.generate_num(4)]} flora.""")




planetA = Planet()
print(planetA.generate_planet())

