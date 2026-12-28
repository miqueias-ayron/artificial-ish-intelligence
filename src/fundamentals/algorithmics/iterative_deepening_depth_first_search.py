from fundamentals.node import Node
from fundamentals.algorithmics.deep_first_search import DeepFirstSearch

class IterativeDeepeningDepthFirstSearch:

    def __init__(self, initial: Node):
        self.initial = initial

    def iterative_deepening_depth_first_search(self)->Node:
        depth = 0

        while True:
            search = DeepFirstSearch(self.initial, depth)
            result = search.deep_first_search()

            if result is not None:
                return result
            
            depth += 1