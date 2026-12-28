GRID = (100,100,100)
OBSTACLES = [
    (7, 16, 64), (50, 74, 32),
    (41, 21, 16),(44, 49, 95),
    (24, 9, 56)
]

class State:

    def __init__(self, position: tuple[int, int, int], goal: tuple[int, int, int]):
        self.position = position
        self.goal = goal
        
    def successors(self)-> list['State']:
        successors = []
        actions = [
            (1,0,0), (-1,0,0),
            (0,1,0), (0,-1,0),
            (0,0,1), (0,0,-1)
        ]

        x, y, z = self.position
        max_x, max_y, max_z = GRID

        for dx, dy, dz in actions:
            nx, ny, nz = x + dx, y + dy, z + dz
            if 0 <= nx < max_x and 0 <= ny < max_y and 0 <= nz < max_z:
                successors.append(State((nx, ny, nz), self.goal))
        
        return successors
     
    def is_goal(self):
        return self.position == self.goal
    
    def cost(self):
        if self.position in OBSTACLES:
            return 2
        return 1

    def h(self):
        manhattan = 0
        for i in range(len(self.position)):
            manhattan += abs(self.position[i] - self.goal[i])
        return manhattan

    def env(self):
        return tuple(self.position)