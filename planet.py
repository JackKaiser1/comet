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
        opening = self.opening_options[self.roll.generate_num(3)]
        color = self.color_options[self.roll.generate_num(4)]
        terrain = self.terrain_options[self.roll.generate_num(4)]
        flora = self.flora_options[self.roll.generate_num(4)]

        return opening, color, terrain, flora
    
    def harvest(self, generate):
        opening, color, terrain, flora = self.generate_planet()
        if color == "rocky" or color == "desert":
            mineral = "salt"
        elif color == "swampy" or color == "lush":
            mineral = "iron"
        else:
            mineral = "coal"

        if terrain == "brown" or terrain == "red":
            scrap = "metal fragment"
        elif terrain == "green" or terrain == "purple":
            scrap = "rusty cog"
        else: 
            scrap = "metal bar"

        if flora == "overgrown" or flora == "poisonous":
            plant = "plant fibre"
        if flora == "sparse" or flora == "enourmous":
            plant = "vines"
        else: 
            plant = "resin"

        print(f"""
        {opening} 
        {color} planet with a
        {terrain} terrain and 
        {flora} flora.""")

        print(f"""
        q to harvest {mineral}
        w to harvest {scrap}         
        e to harvest {plant}""")

        # print(color)
        # print(terrain)
        # print(flora)

        # choice = str(input())
        # if choice == "q":





planetA = Planet()
print(planetA.generate_planet())

