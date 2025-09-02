from character import Character
class Interaction_a(Character):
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
        print("""
        *An old man approaches nimbly with an off-kilter gait*""")
        print("""
        > Greetings traveller, how are you?""")
        print()
        print("""
        q: Fine, thanks for asking""")
        print("""
        w: I’m not doing well to be honest""")
        self.options(self.talk2, self.talk10)
        self.talk2

    def talk2(self):
        print()
        print("""
        > Oh that is so wonderful to hear! 
          I have happened across so many unfortunate souls as of recent.  
          I am compelled to ask, what brings you joy?""")
        print()
        print("""
        q: I’m not sure to be honest""")
        print("""
        w: I don't know how to answer that""")
        self.options(self.talk3, self.talk3)

    def talk3(self):
        print()
        print("""
        > Well joy must come from somewhere, you don’t dig it out of the ground like a root vegetable.  
          You experience it without even knowing what brings it about.""")
        print()
        print("""
        q: That makes sense when you put it like that. But it still doesn't give me an answer to your question. """)
        print("""
        w: I really don't have an answer""")
        self.options(self.talk4, self.talk4)

    def talk4(self):
        print()
        print("""
        > Well my friend, my question isn’t what matters.  
          It was merely a vehicle in which to ferry your thoughts to the other side of the lake.""")
        print()
        print("""
        q: The lake?""")
        print("""
        w: I'm still not following""")
        self.options(self.talk5, self.talk5)

    def talk5(self):
        print()
        print("""
        > Oh come! It’s just an expression dear traveller!  
          I could sit here and ask what color the sky is until it’s reflected in my face.  
          But see now that wouldn’t do much for either of us.""")
        print()
        print("""
        q: I suppose not, then why ask a question at all?""")
        print("""
        w: Why bother then?""")
        self.options(self.talk6, self.talk6)

    def talk6(self):
        print()
        print("""
        > Well why do anything? Why even breathe if it doesn’t drop something in your hand?""")
        print()
        print("""
        q: You would die if you didn’t breathe.""")
        print("""
        w: Because you'd die""")
        self.options(self.talk7, self.talk7)

    def talk7(self):
        print()
        print("""
        > And why die if you can’t haunt anyone? """)
        print()
        print("""
        q: I don’t think that’s your choice.""")
        print("""
        w: That's not really up to you""")
        self.options(self.talk8, self.talk8)

    def talk8(self):
        print()
        print("""
        > You’re missing the point!  I’m not trying to trick you.  
          I just want you to look inward while you have your youth.""")
        print()
        print("""
        q: Well i’ll ponder your words old man""")
        print("""
        w: I'll think about it""")
        self.options(self.talk9, self.talk9)    

    def talk9(self):
        print()
        print("""
        > Now that brings me joy.""")
        print()
        print("""
        *The old man smiles and lowers his head.  He walks past you*""")

    #-----------------------------------------------------#

    def talk10(self):
        print()
        print("""
        > This is most unfortunate to hear.  
          I do empathize with your words, 
          but I am urged to assure you that regardless of how you are ‘doing’ you are ‘doing’ regardless.""")
        print()
        print("""
        q: What is that supposed to mean?""")
        print("""
        w: What do you mean by that?""")
        self.options(self.talk11, self.talk11)

    def talk11(self):
        print()
        print("""
        > Well it means that you are taking steps!  You are walking the path made for you in this life.  
          You may at times feel that you need to take this road or that road when it is the steps that matter!""")
        print()
        print("""
        q: So my choice don’t matter?""")
        print("""
        w: Do me choices even matter then?""")
        self.options(self.talk12, self.talk12)

    def talk12(self):
        print()
        print("""
        > Your choices matter immensely! However the outcome is where young people such as yourself become obsessed.  
          The attempt to predict is a futile one.  All you can do is make choices, you can’t make outcomes.""")
        print()
        print("""
        q: Then do I have any control?""")
        print("""
        w: That makes it seem like I don't have any control""")
        self.options(self.talk13, self.talk13)

    def talk13(self):
        print()
        print("""
        > Well you have control over your feet don’t you?  Then you grasp the wheel!  
          Make all the turns you see fit, just understand that wherever you end up was always meant for you.  
          This, however, does not mean you need to stop moving.  Grip that wheel until your fingers fly off!""")
        print()
        print("""
        q: I don’t think that’s the expression.""")
        print("""
        w: I'm not sure if I understand""")
        self.options(self.talk14, self.talk14)

    def talk14(self):
        print()
        print("""
        > Ah but the message was received was it not?  
          You mustn't get too comfortable with what you understand, young traveler! """)
        print()
        print("""
        *The old man smiles and lowers his head.  He walks past you*""")






# interact = Interaction_a()
# interact.talk1()

