import networkx as nx
import matplotlib.pyplot as plt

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


# Function to perform DFS and record start/finish times
def dfs(graph, start_vertex, visited, start_time, finish_time, parent, time):
    visited.add(start_vertex)
    time[0] += 1
    start_time[start_vertex] = time[0]

    for neighbor in graph.neighbors(start_vertex):
        if neighbor not in visited:
            parent[neighbor] = start_vertex
            dfs(graph, neighbor, visited, start_time, finish_time, parent, time)

    time[0] += 1
    finish_time[start_vertex] = time[0]


# Function to get the transpose of a graph
def transpose_graph(graph):
    return graph.reverse(copy=True)


# Step 1: Perform DFS on the original graph
def kosaraju_scc(graph):
    visited = set()
    start_time = {}
    finish_time = {}
    parent = {}
    time = [0]  # Time counter as a list to preserve state

    # DFS on the original graph to fill finish times
    for node in graph.nodes():
        if node not in visited:
            dfs(graph, node, visited, start_time, finish_time, parent, time)

    # Step 2: Create the transpose of the graph
    transposed_graph = transpose_graph(graph)

    # Step 3: Perform DFS on the transposed graph in the order of decreasing finish times
    visited.clear()
    sccs = []

    # Sort nodes by decreasing finish time
    nodes_by_finish_time = sorted(finish_time, key=finish_time.get, reverse=True)

    for node in nodes_by_finish_time:
        if node not in visited:
            # For each DFS tree, we collect the nodes that form an SCC
            scc = []
            dfs(transposed_graph, node, visited, start_time, finish_time, parent, time)
            scc.append(node)
            sccs.append(scc)

    return sccs, start_time, finish_time


# Step 4: Get SCCs and DFS on transposed graph
sccs, start_time, finish_time = kosaraju_scc(G)

# Output SCCs
print("\nStrongly Connected Components (SCCs):")
for scc in sccs:
    print(scc)

# Visualize the transposed graph and DFS traversal
plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G, seed=42)

# Draw the transposed graph
nx.draw(G.reverse(), pos, with_labels=True, node_size=1200, node_color="skyblue", font_size=12, font_weight="bold",
        edge_color="lightgray", arrows=True)
plt.title("Transpose Graph with DFS Traversal")

plt.show()

# Print the start and finish times for DFS on the transposed graph
print("\nStart and Finish Times (on Transposed Graph):")
for node in sorted(G.nodes()):
    print(f"{node}: Start = {start_time[node]}, Finish = {finish_time[node]}")
