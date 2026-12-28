from aigyminsper.search import State
from aigyminsper.search.search_algorithms import BuscaProfundidade

GRID = (8,8)
ORIGIN = (2,3)

class Horse(State):

    def __init__(self, op: str, position:tuple[int,int], visiteds:list[tuple[int, int]], movments:int):
        super().__init__(op)
        self.position = position
        self.visiteds = visiteds
        self.movments = movments

    def exits(self):
        max_x, max_y = GRID
        x, y = self.position
        count = 0
        for dx, dy in [(2,1), (2,-1), (1,2), (1,-2), (-2,1), (-2,-1), (-1,2), (-1,-2)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < max_x and 0 <= ny < max_y and (nx, ny) not in self.visiteds:
                count += 1
        return count

    def successors(self):
        successors = []
        actions = [
             (2,1), (2,-1), (1,2), (1,-2),
             (-2,1), (-2,-1), (-1,2), (-1,-2)   
        ]

        max_x, max_y = GRID
        x, y = self.position

        for action in actions:

            dx, dy = action
            nx, ny = x + dx, y + dy

            if (nx, ny) not in self.visiteds and 0 <= nx < max_x and 0 <= ny < max_y:

                if (nx, ny) == ORIGIN and self.movments < GRID[0]**2 - 1:
                    continue

                visiteds = self.visiteds.copy()
                visiteds.append((nx, ny))

                successors.append(Horse(f"{(nx, ny)}", (nx, ny), visiteds, self.movments + 1))

        successors.sort(key=lambda s: s.exits(), reverse=True)
        return successors

    def is_goal(self):
        return self.movments != 0 and self.position == ORIGIN

    def cost(self):
        return 1

    def description(self):
        return "Knight's Tour"
    
    def h(self):
        return

    def env(self):
        return str((self.position, self.visiteds))

def main():

    inicial = Horse("inicio", ORIGIN, [], 0)

    algorithm = BuscaProfundidade()
    result = algorithm.search(inicial, m=GRID[0]**2)

    if result:
        print(result.show_path())
    else:
        print("Nenhuma solução encontrada")

if __name__ == "__main__":
    main()