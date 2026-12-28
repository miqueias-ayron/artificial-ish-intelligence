from fundamentals.node import Node
from collections import deque

class BreadthFirstSearch:
    
    def __init__(self, initial: Node, depth:int):
        self.initial = initial
        self.depth = depth

    def breadth_first_search(self)-> Node | None:

        fila = deque([self.initial])
        visiteds = set([self.initial.state.env()])

        while fila:

            n = fila.popleft()

            if n.state.is_goal():
                return n
            
            for state in n.state.successors():

                if state.env() in visiteds:
                    continue

                visiteds.add(state.env()) # marcacao na geracao - o primeiro caminho encontrado ate esse estado e o melhor

                fila.append(Node(state = state, father = n, depth = n.depth + 1, g = n.g + state.cost()))

        return None