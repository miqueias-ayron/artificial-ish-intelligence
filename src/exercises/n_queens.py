from aigyminsper.search.graph import CspState
from aigyminsper.search.csp_algorithms import SubidaMontanha, SubidaMontanhaEstocastico
from random import *

GRID = (8,8)

class NQueens(CspState):

    def __init__(self, op:str, queens: list[tuple[int, int]]):
        super().__init__(op)
        self.queens = queens
            
    def successors(self):
        successors = []
        actions = [
            (1,0), (-1,0), (0,1), (0,-1),
            (1,1), (1,-1), (-1,-1), (-1,1)
                   ]
        x_max, y_max = GRID

        for i in range(len(self.queens)):

            x, y = self.queens[i]

            for action in actions:
                dx, dy = action
                nx, ny = x + dx, y + dy
                if (nx, ny) not in self.queens and 0 <= nx < x_max and 0 <= ny < y_max:
                    queens = self.queens.copy()
                    queens[i] = (nx, ny)
                    successors.append(NQueens(f"{(x, y)}->{(nx, ny)}", queens))
                    
        return successors

    def is_goal(self):
        return self.h() == 0

    def h(self):
        counter = 0
        for i in range(len(self.queens)):
            for j in range(i+1 , len(self.queens)):
                if self.queens[i][0]==self.queens[j][0] or self.queens[i][1]==self.queens[j][1] or abs(self.queens[i][0]-self.queens[j][0]) == abs(self.queens[i][1]-self.queens[j][1]):
                    counter += 1 
        return counter

    def description(self):
        return "N Queens"

    def cost(self):
        return 1

    def env(self):
        return str(self.queens)

    def random_state(self):
        casas = [(x, y) for x in range(GRID[0]) for y in range(GRID[1])]
        self.queens = sample(casas, len(self.queens))

def main():
    initial = NQueens(op="initial", queens=[
        (6, 4), (6, 3), (5, 4), (5, 0),
        (3, 5), (5, 2), (4, 7), (4, 0)
    ])

    # algorithm = SubidaMontanha()
    algorithm = SubidaMontanhaEstocastico()
    result = algorithm.search(initial)

    print("Rainhas:", result.queens)
    print("h =", result.h())
    if result.is_goal():
        print("Solução encontrada")
    else:
        print("Travou num mínimo local")


if __name__ == "__main__":
    main()  