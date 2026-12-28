from fundamentals.node import Node
from collections import deque

class DeepFirstSearch:

    def __init__(self, initial: Node, m:int):
        self.initial = initial
        self.m = m

    def deep_first_search(self)-> Node | None:

        pilha = deque([self.initial])
        visiteds = set([self.initial.state.env()])

        while pilha:
            n = pilha.pop()
            if n.state.is_goal():
                return n
            if n.depth < self.m:
                for state in n.state.successors():
                    if state.env() in visiteds:
                        continue
                    visiteds.add(state.env())
                    pilha.append(Node(state = state, father = n, depth= n.depth + 1, g = n.g + state.cost()))

        return None