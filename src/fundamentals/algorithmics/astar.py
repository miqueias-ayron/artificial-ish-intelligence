from fundamentals.node import Node
from heapq import heappush, heappop
from itertools import count


class AStar:

    def __init__(self, initial: Node):
        self.initial = initial

    def a_star(self):
        openeds = []
        visiteds = set()
        counter = count()

        heappush(openeds, (self.initial.g + self.initial.state.h() , next(counter), self.initial))

        while openeds:
            _, _, n = heappop(openeds)

            if n.state.env() in visiteds: # um estado visitado nao e expandido novamente 
                continue

            visiteds.add(n.state.env()) # marcacao na expansao: o primeiro caminho a sair da fila e o melhor
            
            if n.state.is_goal():
                return n
            
            for state in n.state.successors():

                if state.env() in visiteds: # um estado visitado nao volta pra fila como filho
                    continue

                son = Node(state = state, father = n, depth = n.depth + 1, g = n.g + state.cost())
                heappush(openeds, (son.g + son.state.h(), next(counter), son))

        return None