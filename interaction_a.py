from character import Character
class interaction_a(Character):
    def __init__(self):
        pass

    def options(self, option1, option2):
        while True:
            choice = str(input())
            if choice == "q":
                option1()
                break
            elif choice == "w":
                option2()
                break
            else:
                print("enter either q or w")

    def talk1(self):
        print()
        print("Hello how are you?")
        print()
        print("q: I am good")
        print("w: I am bad")
        self.options(self.talk2, self.talk3)
        self.talk2

    def talk2(self):
        print()
        print("Thats good to hear. Where are you from?")
        print()
        print("q: I am from the north")
        print("w: I am from the south")

    def talk3(self):
        print()
        print("That's unfortunate, why is that?")
        print()
        print("q: I dont feel good")
        print("w: I dont know")

    

interact = interaction_a()
interact.talk1()