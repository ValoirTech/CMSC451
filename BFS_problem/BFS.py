import networkx as nx
import matplotlib.pyplot as plt

# List of edges
edges = [
    ('A', 'C'),
    ('A', 'B'),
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
    ('K', 'J'),
    ('E', 'G'),
]

# Create the graph
G = nx.Graph()
G.add_edges_from(edges)

# Perform BFS traversal from node 'A'
bfs_tree_edges = []
bfs_nodes = []
visited = set()
queue = ['A']

while queue:
    node = queue.pop(0)
    if node not in visited:
        visited.add(node)
        bfs_nodes.append(node)
        neighbors = sorted(G.neighbors(node))  # Sorting neighbors for alphabetical order
        for neighbor in neighbors:
            if neighbor not in visited:
                bfs_tree_edges.append((node, neighbor))
                queue.append(neighbor)

# Print BFS traversal result
print("BFS Traversal Order:", bfs_nodes)

# Draw the graph with BFS tree highlighted
plt.figure(figsize=(8, 6))

# Get positions for nodes
pos = nx.spring_layout(G, seed=42)

# Draw all the edges in the graph
nx.draw(
    G, pos,
    with_labels=True,
    node_size=1200,
    node_color="skyblue",
    font_size=12,
    font_weight="bold",
    edge_color="lightgray"
)

# Highlight the BFS tree edges
nx.draw_networkx_edges(
    G, pos, edgelist=bfs_tree_edges,
    edge_color="red", width=2
)

plt.title("Graph with BFS Traversal Highlighted")
plt.show()
