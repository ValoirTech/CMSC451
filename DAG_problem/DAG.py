import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# Directed edge list (initial graph)
edges = [
    ('A', 'B'),
    ('A', 'C'),
    ('C', 'F'),
    ('C', 'B'),
    ('B', 'G'),
    ('B', 'E'),
    ('F', 'C'),
    ('C', 'D'),
    ('I', 'D'),
    ('D', 'H'),
    ('H', 'I'),
    ('E', 'J'),
    ('E', 'K'),
    ('E', 'H'),
    ('E', 'G'),
    ('K', 'J'),
    ('G', 'A'),
]

# Create the directed graph
G = nx.DiGraph()
G.add_edges_from(edges)


# Function to remove back edges
def remove_back_edges(graph):
    # Initialize variables for DFS
    visited = set()
    recursion_stack = set()
    back_edges = []

    def dfs(v):
        visited.add(v)
        recursion_stack.add(v)
        for neighbor in graph.neighbors(v):
            if neighbor not in visited:
                dfs(neighbor)
            elif neighbor in recursion_stack:
                # If neighbor is in recursion stack, it's a back edge
                back_edges.append((v, neighbor))
        recursion_stack.remove(v)

    # Perform DFS to identify back edges
    for node in graph.nodes():
        if node not in visited:
            dfs(node)

    # Remove the back edges from the graph
    graph.remove_edges_from(back_edges)
    return back_edges


# Function to perform DFS and record start/finish times
def dfs_times(graph, start_vertex):
    visited = set()
    start_time = {}
    finish_time = {}
    parent = {}
    time = [0]  # Mutable list to keep track of time

    def dfs(v):
        visited.add(v)
        time[0] += 1
        start_time[v] = time[0]
        print(f"Start time of {v}: {start_time[v]}")

        for neighbor in graph.neighbors(v):
            if neighbor not in visited:
                parent[neighbor] = v
                dfs(neighbor)

        time[0] += 1
        finish_time[v] = time[0]
        print(f"Finish time of {v}: {finish_time[v]}")

    dfs(start_vertex)
    return start_time, finish_time


# Function to get topological order using DFS finish times
def topological_sort_dfs(finish_time):
    # Sort vertices by finish time in descending order
    sorted_nodes = sorted(finish_time, key=finish_time.get, reverse=True)
    return sorted_nodes


# Function to perform topological sort using BFS (Kahn's Algorithm)
def topological_sort_bfs(graph):
    in_degree = {node: 0 for node in graph.nodes()}

    # Calculate in-degree of each node
    for node in graph.nodes():
        for neighbor in graph.neighbors(node):
            in_degree[neighbor] += 1

    # Queue for nodes with in-degree 0
    queue = deque([node for node in graph.nodes() if in_degree[node] == 0])

    topological_order = []

    while queue:
        node = queue.popleft()
        topological_order.append(node)

        # Decrease in-degree for neighbors and add to queue if in-degree becomes 0
        for neighbor in graph.neighbors(node):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return topological_order


# Step 1: Remove back edges to create a DAG
back_edges = remove_back_edges(G)

# Step 2: Perform DFS and record start/finish times
start_time, finish_time = dfs_times(G, 'A')

# Step 3: Get the topological order based on finish times from DFS
topological_order_dfs = topological_sort_dfs(finish_time)

# Step 4: Get the topological order using BFS (Kahn's Algorithm)
topological_order_bfs = topological_sort_bfs(G)

# Output the results
print("\nTopological Order (DFS-based):", topological_order_dfs)
print("\nTopological Order (BFS-based, Kahn's Algorithm):", topological_order_bfs)

# Visualize the graph without back edges
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_size=1200, node_color="skyblue", font_size=12, font_weight="bold",
        edge_color="lightgray", arrows=True)
plt.title("Directed Graph with Back Edges Removed (DAG)")
plt.show()