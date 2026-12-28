from __future__ import annotations
from fundamentals.state import State

class Node:
    
    def __init__(self, state: State, father: Node, depth: int, g: int):
        self.state = state
        self.father = father
        self.depth = depth
        self.g = g
        