import random

class Roll:
    def __init__(self):
        pass

    def generate_num(self, max) -> int:
        rand_num = random.randint(0, max)
        return rand_num