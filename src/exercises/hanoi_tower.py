from aigyminsper.search import State
from aigyminsper.search.search_algorithms import BuscaProfundidade, BuscaLargura
from collections import deque

DISCS = 5
DESTINO = 2

class Hanoi(State):

    def __init__(self, op, poles: list[deque[int]]):
        super().__init__(op)
        self.poles = poles

    def successors(self):

        successors = []

        for i in range(3):
            if not self.poles[i]:
                continue

            top_disk = self.poles[i][-1]

            for j in range(3): 
                if j == i:
                    continue

                if not self.poles[j] or self.poles[j][-1] > top_disk:
                    new_poles = [deque(p) for p in self.poles]
                    new_poles[i].pop()
                    new_poles[j].append(top_disk)
                    successors.append(Hanoi(f"{i} -> {j}", new_poles))

        return successors

    def is_goal(self):
        return self.poles[DESTINO] == deque(range(DISCS, 0, -1)) 

    def cost(self):
        return 1

    def description(self):
        return "Tower of Hanoi"

    def env(self):
        return str(self.poles)


def main():

    inicial = Hanoi("inicio", [deque(range(DISCS, 0, -1)), deque(), deque()])

    # algorithm = BuscaProfundidade()
    algorithm = BuscaLargura()
    result = algorithm.search(inicial, pruning="general")

    if result:
        print(result.show_path())
    else:
        print("Nenhuma solução encontrada")

if __name__ == "__main__":
    main()