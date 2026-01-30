# Python code for hill-climbing local search algorithm
# trying to solve the 8-queens problem

# simple_map = {
#     # 1 is obstacle, 0 is walkable
#     'grid': [
#         [0, 0, 0, 1, 0, 0, 0, 0],
#         [0, 1, 0, 1, 0, 0, 0, 0],
#         [0, 1, 0, 0, 0, 1, 1, 0],
#         [0, 0, 0, 1, 0, 1, 0, 0],
#         [1, 1, 0, 1, 0, 0, 0, 0],
#         [0, 0, 0, 0, 1, 1, 1, 0],
#         [0, 1, 1, 0, 0, 0, 0, 0],
#         [0, 0, 0, 0, 0, 1, 0, 0]
#     ],
#     'start': (0, 0),
#     'goal': (7, 7)
# }

simple_map = {
    'grid': [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 1, 0, 1, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ],
    'start': (0, 0),
    'goal': (2, 2)
}

import heapq

class HillClimb:
    def __init__(self):
        # A STATE in this problem is defined as (row, col)
        self.start = simple_map['start']
        self.goal = simple_map['goal']

    def manhattan(self, state):
        r, c = state
        rg, cg = self.goal
        return (rg - r) + (cg-c)
    
    def getNeighbors(self, state):
        result = []
        r, c = state
        # hori and verti only
        up = (r-1, c)
        down = (r+1, c)
        left = (r, c-1)
        right = (r, c+1)
        available_neighbors = [up, down, left, right]

        for m in available_neighbors:
            rm, cm = m
            # grid boudary checking
            if (rm >= 0 and cm >= 0) and (rm < len(simple_map['grid']) and cm < len(simple_map['grid'][0])):
                if simple_map['grid'][rm][cm] == 0:
                    result.append(m) # Returns a list of TUPLES (row, col)
        return result
    
    def solve(self):
        current_pos = self.start

        # No queue
        explored = set()

        while current_pos:
            neighbors_list = []
            explored.add(current_pos)

            if current_pos == self.goal:
                print("I found it.")
                return

            neighbors = self.getNeighbors(current_pos)
            for n in neighbors:
                if n not in explored:
                    manhat = self.manhattan(n)
                    heapq.heappush(neighbors_list, (manhat, n))

            if len(neighbors_list) == 0:
                print("Can't go anymore")
                return
            
            best_neighbor = heapq.heappop(neighbors_list)
            h, go_next = best_neighbor
            current_pos = go_next
        print("No possible result for Hill-climbing")


h = HillClimb()
h.solve()