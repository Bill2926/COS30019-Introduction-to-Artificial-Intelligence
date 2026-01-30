import heapq

class Problem:
    def __init__(self, start, goal, graph):
        self.start = start
        self.goal = goal
        self.graph = graph  # Dict type
    
    def is_goal(self, node):
        if node == self.goal:
            return True
        else: return False
    
    def get_neighbors(self, node):
        neighbors = {}
        if node in self.graph:
            for node, cost in self.graph[node].items():
                neighbors[node] = cost
            return neighbors
    
    def solution_path(self, dict, goal_node):
        path = []
        current_node = goal_node
        path.append(goal_node)
        while current_node:
            parent_node = dict[current_node]
            if parent_node == None:
                break
            path.append(parent_node)
            current_node = parent_node
        
        path = path[::-1]
        for n in range (len(path) - 1):
            print(f"From {path[n]} go to {path[n+1]}")
    
# UCS logic
def ucs(problem):
    priorQueue = []
    sNode = problem.start
    heapq.heappush(priorQueue, (0, sNode))
    explored = set()
    cost_so_far = {
        sNode: 0
    }
    parentDict = {
        # Current node: its parent NODE
        sNode: None
    }

    # Main loop
    while len(priorQueue) > 0:
        current_cost, current_node = heapq.heappop(priorQueue)

        if problem.is_goal(current_node):   # Goal test
            problem.solution_path(parentDict, current_node)
            return
        
        if current_node not in explored:
            explored.add(current_node)

            # Expand neighbors
            neighbors = problem.get_neighbors(current_node) # Returns a dict
            for neighbor_node, their_cost in neighbors.items():
                new_cost = current_cost + their_cost
                if neighbor_node not in cost_so_far or new_cost < cost_so_far[neighbor_node]:
                    """
                    the first condition: if this is the first time we discovered this neighbor
                    the second conditon: we've seen this neighbor but if the new path cost through this neighbor
                    better than last time ? if yes=> update the cheaper cost
                    """
                    cost_so_far[neighbor_node] = new_cost
                    parentDict[neighbor_node] = current_node
                    heapq.heappush(priorQueue, (new_cost, neighbor_node))
    print("No solution found for UCS.")
                

# example_graph = {
#     'A': {'B': 2, 'C': 5},
#     'B': {'D': 7, 'C': 1},
#     'C': {'D': 3},
#     'D': {}
# }

graph = {
    'A': {'B': 2, 'C': 5},
    'B': {'D': 10},  # ← Expensive path
    'C': {'D': 1},   # ← Cheap path!
    'D': {}
}

problem = Problem("A", "D", graph)
ucs(problem)
