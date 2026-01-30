from collections import deque
from bfs import Problem, BFS

class DFS:
    # FILO: FIRST IN LAST OUT
    def __init__(self):
        self.frontier = deque()
        self.explored = set()
        self.parent = {}
        self.count = 0

    def solve(self, problem):
        startNode = problem.start
        
        if problem.is_goal(startNode):
            problem.solution_path(self.parent, startNode)
            return
        
        self.frontier.appendleft(startNode)
        self.parent[startNode] = None
        while len(self.frontier) > 0:
            currentN = self.frontier.popleft()
            self.count += 1
            
            if problem.is_goal(currentN):
                problem.solution_path(self.parent, currentN)
                return

            neighbors = problem.get_neighbors(currentN)
            for n in neighbors:
                if n not in self.explored and n not in self.frontier:
                    if problem.is_goal(n):
                        self.parent[n] = currentN
                        problem.solution_path(self.parent, n, self.count)
                        self.count += 1
                        return
                    
                    self.frontier.appendleft(n)
                    self.parent[n] = currentN
        
        print("No solution found for DFS.")

# graph1 = {
#     'A': ['B', 'C'],
#     'B': ['D', 'E'],
#     'C': ['F'],
#     'D': [],
#     'E': ['G'],
#     'F': [],
#     'G': []
# }

graph3 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': ['F'],
    'E': ['F'],
    'F': ['G'],
    'G': []
}

# problem = Problem("A", "G", graph1)
# problem = Problem("A", "F", graph1)
problem = Problem("A", "G", graph3)

dfs = DFS()
bfs = BFS()

bfs.solve(problem) 
print("="*10)
dfs.solve(problem) 
   