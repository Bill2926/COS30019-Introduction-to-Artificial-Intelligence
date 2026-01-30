# Greedy BFS from scratch
# This specifically solves the Romanian road problem

from collections import deque
import heapq
from nodes import ROMANIA_MAP, H_SLD

class Node:
    def __init__(self, state, parent_node, cost):
    # node= <state, parent-node, action, path-cost, depth>
        self.s = state
        self.pn = parent_node
        self.c = cost

class Greedy:
    def __init__(self, start, goal):
        self.start_state = start
        self.goal_state = goal
        self.map = ROMANIA_MAP
        self.sld = H_SLD
    
    def getNeighbors(self, state):
        if state in self.map:
            neighbors = self.map[state] # return a dict of neighbors
            return neighbors
        else: return None
    
    def solution_path(self, goal_node):
        path = []
        total_cost = 0
        current_node = goal_node
        path.append(goal_node.s)    # Add the goal STATE
        while current_node.pn != None:
            parent_node = current_node.pn
            total_cost += current_node.c
            path.append(parent_node.s)  # Add the goal's parent STATE
            current_node = parent_node
        
        path = path[::-1]
        for i in range (len(path) - 1):
            print(f"From {path[i]} go to {path[i+1]}")
        print(f"Total distance (cost): {total_cost} km")

    def solve(self):
        """
        heapq will compare the first element of a TUPLE
        => we must store the node expansion as TUPLE (heuristic, NODE)
        """
        start_node = Node(self.start_state, None, cost=0)

        prior_q = []    # Holds TUPLE (heu, node)
        state_name_frontier = set() # to look up if the state already in frontier
        explored = set()
        heapq.heappush(prior_q, (0, start_node))
        state_name_frontier.add(self.start_state)

        while len(prior_q) > 0:
            heu, current_node = heapq.heappop(prior_q)  # Unpack a tuple
            state_name_frontier.remove(current_node.s)
            current_state = current_node.s

            # in case the start node is already the goal
            if current_state == self.goal_state:
                self.solution_path(current_node)
                return
            
            explored.add(current_state)

            neighbors = self.getNeighbors(current_state)    # we got a neighbor DICT here
            for n, c in neighbors.items():
                # n is the city name, c (not heu) is the cost to go there from the current_state
                if n not in explored and n not in prior_q:
                    if n == self.goal_state:
                        goal_node = Node(n, current_node, c)
                        self.solution_path(goal_node)
                        return
                    
                    # retrieve the heu value of each neighbor
                    heu = self.sld[n]
                    neighborNode = Node(n, current_node, c)
                    heapq.heappush(prior_q, (heu, neighborNode))
                    state_name_frontier.add(n)


# g = Greedy("Arad", "Bucharest")
# g.solve()