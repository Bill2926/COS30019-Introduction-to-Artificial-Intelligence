from collections import deque

class State:
    """
    Basically just displaying name aka State name
    """
    def __init__(self, cs):
        self.name = cs
    
    def __eq__(self, value):
        if value == self.name: 
            return True 
        else: 
            return False 
    
    def __hash__(self):
        """
        Hash is like creating a numeric fingerprint for the State we are in
        so that when the computer check for duplicated nodes, it wont have to
        search for each node => waste of time
        Instead it will jump right there with the fingerprint on their hand.
        """
        return hash(self.name)
    
    def __repr__(self):
        return f"State: {self.name}"

class Node:
    """
    Node holds state and node (current state, and the parent NODE that lead to this)
    """
    def __init__(self, state, parent=None):
        self.state = state
        self.parent = parent
    
    def solution_back_track(self):
        path_list = []
        node = self

        while node:
            path_list.append(node.state)
            node = node.parent
        
        # Reverse the list
        path_list = path_list[::-1]
        for i in range(len(path_list) - 1):
            current = path_list[i].name
            next_step = path_list[i+1].name
            print(f"From {current} go to {next_step}")

class Problem:
    """
    Problem holds states (start and goal)
    """
    def __init__(self, start, goal, map_dict):
        self.start_s = start
        self.goal_s = goal
        self.map_dict = map_dict
    
    def get_successors(self, state):
        state_objs = []
        if state.name in self.map_dict:
            neighbors = self.map_dict[state.name]
            for n in neighbors:
                state_objs.append(State(n))
        return state_objs

    def is_goal(self, state):
        if state == self.goal_s:
            return True
        else: return False

# Week 3 Search Algorithms

def breadth_first_search(problem):
    exploredSet = set() # Avoid duplicated states => infinite search
    startNode = Node(problem.start_s)
    theFrontier = deque([startNode])    # Node discovered but not explored

    if problem.is_goal(startNode.state):
        startNode.solution_back_track()
        return True

    while len(theFrontier) > 0:
        node = theFrontier.popleft()
        exploredSet.add(node.state)
        neighbors = problem.get_successors(node.state) # Pass the current state to find its neighbours
        for n in neighbors:
            childNode = Node(n, node)
            if n not in exploredSet and n not in [node.state for node in theFrontier]:
                if problem.is_goal(childNode.state): 
                    childNode.solution_back_track()
                    return
                else: theFrontier.append(childNode)
    print("No solution found for BFS.")


def depth_first_search(problem):
    startState = problem.start_s
    startNode = Node(startState)
    explored = set()
    frontier = deque([startNode])

    if problem.is_goal(startState):
        startNode.solution_back_track()

    while len(frontier) > 0:
        node = frontier.pop()
        explored.add(node.state)    # Holds explored STATE
        neighbors = problem.get_successors(node.state)
        for n in neighbors:
            childNode = Node(n, node)
            # Last in First Out (LIFO)
            if n not in explored and n not in [node.state for node in frontier]:
                if problem.is_goal(childNode.state):
                    childNode.solution_back_track()
                    return
                else:
                    frontier.append(childNode)
    print("No solution found for DFS.")


# import heapq    # Heap queue or prior queue lets us quickly access the min or max element in the queue
# def uniform_cost_search(problem):
#     startNode = Node(problem.start_s)
#     priorQ = [(0, startNode)]
#     cost_so_far = {
#         startNode: 0
#     }
#     explored = set()
#     parent = {
#         # current node: their parent node
#         startNode: None
#     }

#     while len(priorQ) > 0:
#         current_cost, current_node = heapq.heappop(priorQ)
        
#         if problem.is_goal(current_node.state):







# my_map = {
#     "A": ["B", "C", "E"],
#     "B": ["D"],
#     "C": ["D", "E"],
#     "D": ["E"],
#     "E": []
# }

test_map = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "A"],
    "D": [],
    "E": ["G"],
    "F": ["G"],
    "G": []
}

example_graph = {
    'A': {'B': 2, 'C': 5},
    'B': {'D': 7, 'C': 1},
    'C': {'D': 3},
    'D': {}
}

# Create your starting objects
start_s = State("A")
goal_s = State("G")
prob = Problem(start_s, goal_s, example_graph)

# Run the search
# result = breadth_first_search(prob)
# result = depth_first_search(prob)
# result = uniform_cost_search(prob)
# print(result)