from fundamentals.node import Node
from heapq import heappush, heappop
from itertools import count


class GreedySearch:

    def __init__(self, initial: Node):
        self.initial = initial

    def greedy_search(self):
        openeds = []
        visiteds = set([self.initial.state.env()])
        counter = count()

        heappush(openeds, (self.initial.state.h(), next(counter), self.initial))

        while openeds:
            _, _, n = heappop(openeds)
            if n.state.is_goal():
                return n
            for state in n.state.successors():
                if state.env() in visiteds:
                    continue
                visiteds.add(state.env())
                son = Node(state = state, father = n, depth = n.depth + 1, g = n.g + state.cost())
                heappush(openeds, (son.state.h(), next(counter), son))

        return None