from aigyminsper.search import State
from aigyminsper.search.search_algorithms import AEstrela

TARGET = {
    1:(0,0), 2:(0,1), 3:(0,2),
    4:(1,0), 5:(1,1), 6:(1,2), 
    7:(2,0), 8:(2,1)
}

class Puzzle(State):
    def __init__(self, op:str, pieces:dict[int, tuple[int, int]], empty: tuple[int, int]):
        super().__init__(op)
        self.pieces = pieces
        self.empty = empty

    def successors(self):
        successors = []
        actions = [(1,0), (-1,0), (0,1), (0,-1)]

        for key, value in self.pieces.items():

            x, y = value

            for action in actions:
                dx, dy = action
                nx, ny = x + dx, y + dy

                if (nx, ny) == self.empty:
                    pieces = self.pieces.copy()
                    pieces[key] = (nx, ny)
                    successors.append(Puzzle(f"{key}: {(x,y)}->{(nx, ny)}", pieces, (x, y)))

        return successors

    def is_goal(self):
        return self.pieces == TARGET

    def cost(self):
        return 1

    @staticmethod
    def manhattan(a:tuple[int, int], b:tuple[int, int]):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    def h(self):
        return sum([self.manhattan(self.pieces[piece], TARGET[piece]) for piece in self.pieces])

    def description(self):
        return "8-Puzzle"
    
    def env(self):
        return str(self.pieces)


def main():
    initial = Puzzle( "inicio",
    {
        7: (0, 0), 4: (0, 1), 1: (0, 2),
        2: (1, 0),            5: (1, 2),
        3: (2, 0), 6: (2, 1), 8: (2, 2),
    },
    (1, 1)   # espaço vazio no centro
    )

    algorithmic = AEstrela()
    result = algorithmic.search(initial, pruning="general")

    if result:
        print(result.show_path())
    else:
        print("Nenhuma solução encontrada")


if __name__=="__main__":
    main()