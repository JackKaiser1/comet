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
        print("*An old man approaches nimbly with an off-kilter gait*")
        print("Greetings traveller, how are you?")
        print()
        print("q: Fine, thanks for asking")
        print("w: I'm doing well")
        self.options(self.talk2, self.talk2)
        self.talk2

    def talk2(self):
        print()
        print("Oh that is so wonderful to hear! I have happened across so many unfortunate souls as of recent.  I am compelled to ask, what brings you joy?")
        print()
        print("q: I’m not sure to be honest")
        print("w: I don't know how to answer that")
        self.options(self.talk3, self.talk3)

    def talk3(self):
        print()
        print("Well joy must come from somewhere, you don’t dig it out of the ground like a root vegetable.  You experience it without even knowing what brings it about.")
        print()
        print("q: That makes sense when you put it like that.  But it still doesn't give me an answer to your question. ")
        print("w: I really don't have an answer")

    

interact = interaction_a()
interact.talk1()