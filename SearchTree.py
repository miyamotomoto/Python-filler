class Node:

    def __init__(self, state, parent=None, cost=0):
            self.state = state
            self.parent = parent
            self.cost = cost
            self.children = []

