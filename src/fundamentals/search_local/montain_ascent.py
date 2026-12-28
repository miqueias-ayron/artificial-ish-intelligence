from .state import State

class MontainAscent:

    def __init__(self, initial: State):
        self.initial = initial

    def montain_ascent(self):

        current = self.initial

        while True: 
            
            if current.is_goal():
                return current

            better_successors = [successor for successor in current.successors() if successor.h() < current.h()]

            if not better_successors:
                return current

            current = min(better_successors, key=lambda successor: successor.h())