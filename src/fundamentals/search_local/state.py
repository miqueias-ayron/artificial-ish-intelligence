from math import comb

CHESSBOARD = (8,8)

class State:

    def __init__(self, positions: list[tuple[int, int]]):
        self.positions = positions

    def successors(self):
        successors = []
        actions = [
            (1,0), (-1,0),
            (0,1), (0,-1)
        ]
        x_max, y_max = CHESSBOARD
        
        for i in range(len(self.positions)):
            x, y = self.positions[i]
            for action in actions:
                dx, dy = action
                nx, ny = x + dx, y + dy
                if (nx, ny) not in self.positions and 0 <= nx < x_max and 0 <= ny < y_max:
                   new_positions = self.positions.copy()
                   new_positions[i] = (nx, ny)
                   successors.append(State(new_positions))

        return successors

    def cost(self):
        return 1

    def h(self):
        h = 0
        mapa = [[0,0] for _ in range(CHESSBOARD[0])]

        for position in self.positions:
            mapa[position[0]][0]+=1
            mapa[position[1]][1]+=1

        for rep in mapa:
            h+=comb(rep[0],2)
            h+=comb(rep[1], 2)

        return h

    def is_goal(self):
        return self.h() == 0