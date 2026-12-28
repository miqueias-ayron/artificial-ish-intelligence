from aigyminsper.search.search_algorithms import BuscaLargura
from aigyminsper.search import State

from math import floor, factorial, sqrt

TARGET = 3

class Knuth(State):

    def __init__(self, op: str, value: int | float):
        super().__init__(op)
        self.value = value

    def successors(self):
        successors = []

        if self.value != int(self.value):
            successors.append(Knuth("floor", floor(self.value)))
            successors.append(Knuth("sqrt", sqrt(self.value)))
        else:
            n = int(self.value)
            successors.append(Knuth("factorial", factorial(n)))
            successors.append(Knuth("sqrt", sqrt(n)))
        
        return successors

    def is_goal(self):
        return self.value == TARGET

    def cost(self):
        return 1

    def description(self):
        return "Knuth"

    def env(self):
        if self.value == int(self.value):
            return str(int(self.value))
        return str(self.value)