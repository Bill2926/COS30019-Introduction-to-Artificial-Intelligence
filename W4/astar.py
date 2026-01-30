from greedy import Node
from nodes import ROMANIA_MAP, H_SLD
import heapq

class ASTAR:
    def __init__(self, s, g):
        self.s = s
        self.g = g
        self.m = ROMANIA_MAP

    def solution_path(self, goal_node):
        path = []
        goal_state = goal_node.s
        total_cost_edge = 0
        path.append(goal_state)
        current_node = goal_node
        while current_node.pn != None:
            parent_node = current_node.pn
            total_cost_edge += self.m[current_node.s][parent_node.s]
            path.append(parent_node.s)
            current_node = parent_node
        
        path = path[::-1]   # Reversed
        
        for i in range (len(path)-1):
            print(f"From {path[i]} go to {path[i+1]}")
        print(f"Total distance traveled: {total_cost_edge} km")
    
    def getNeighbors(self, state):
        if state in self.m:
            neighbors = self.m[state]
            return neighbors
        else: return None
    
    def solve(self):
        # Now for A*, the cost attribute is now becomes
        # cost so far for that node aka g(of that node)
        startNode = Node(self.s, None, 0)
        prior_q = []
        # the frontier will hold tuple (f(n), node)
        # where f(n) = g(n) + h(n)
        explored = set()
        name_pq = set()

        heapq.heappush(prior_q, (0, startNode))
        name_pq.add(self.s)
        
        while len(prior_q) > 0:
            fn, currentN = heapq.heappop(prior_q)
            currentS = currentN.s
            name_pq.remove(currentS)

            if currentN.s == self.g:
                self.solution_path(currentN)
                return
            
            explored.add(currentS)
            neighbors = self.getNeighbors(currentS)
            for s, c in neighbors.items():
                # handle the case where there is a better path in the frontier
                if s not in explored:
                    neighbor_cost_so_far = currentN.c + c
                    fNeighbor = neighbor_cost_so_far + H_SLD[s]
                    
                    """
                    Here i delete the immediate goal check to 
                    ensure that the A* find the MOST OPTIMAL one
                    by still adding the goal state as a normal one
                    """

                    # Calculate the evaluation function
                    # f(n) = g(n) + h(n)
                    # g(n) here is = current node g(n) + the new cost to the neigbor (c)
                    neighborN = Node(s, currentN, neighbor_cost_so_far)
                    heapq.heappush(prior_q, (fNeighbor, neighborN))
                    name_pq.add(s)


# a = ASTAR("Arad", "Bucharest")
# a.solve()