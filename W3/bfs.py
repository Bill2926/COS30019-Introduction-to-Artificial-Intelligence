from collections import deque

class Problem:
    def __init__(self, start, goal, graph):
        self.start = start
        self.goal = goal
        self.graph = graph

    def is_goal(self, node):
        return node == self.goal

    def solution_path(self, parentDict, node, count=0):
        path = []
        current = node
        path.append(current)
        while current:
            parent = parentDict[current]
            if not parent:
                break
            path.append(parent)
            current = parent
        
        path = list(reversed(path))
        for i in range (len(path) - 1):
            print(f"From {path[i]} go to {path[i+1]}")
        print(f"This algorithm explored {count} nodes")

    def get_neighbors(self, node):
        # dictionary.get(key, default_value)
        return self.graph.get(node, [])

class BFS:
    # FIFO: FIRST IN FIRST OUT
    def __init__(self):
        self.explored = set()
        self.frontier = deque([])
        self.parent = {}
        self.count = 0
    
    def solve(self, problem):
        startNode = problem.start
        self.frontier.append(startNode)

        # key value: current node, its parent node
        self.parent[startNode] = None

        while len(self.frontier) > 0:
            currentNode = self.frontier.popleft()
            self.count += 1

            if problem.is_goal(currentNode):
                problem.solution_path(self.parent, currentNode)
                return
            
            self.explored.add(currentNode)
            neighbors = problem.get_neighbors(currentNode)
            for n in neighbors:
                if n not in self.explored and n not in self.frontier:
                    if problem.is_goal(n): 
                        self.parent[n] = currentNode
                        problem.solution_path(self.parent, n, self.count)
                        self.count += 1
                        return

                    self.frontier.append(n)
                    self.parent[n] = currentNode

        print("No solution found for BFS.")
