from .state import State
from math import random

class StochasticMontainAscent:

    def __init__(self, initial: State):
        self.initial = initial

    def sthocastic_montain_ascent(self):

        current = self.initial

        while True: 
            
            if current.is_goal():
                return current

            better = [successor for successor in current.successors() if successor.h() < current.h()]

            if not better:
                return current

            current = random.choice(better)