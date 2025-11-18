import networkx as nx
import matplotlib.pyplot as plt

# Create a directed graph
G = nx.DiGraph()

# Add nodes
nodes = ['A', 'B', 'C', 'D', 'E', 'F']
G.add_nodes_from(nodes)

# Add edges with weights (as described in the problem)
edges = [
    ('A', 'B', 2),
    ('A', 'C', 7),
    ('A', 'D', 6),
    ('B', 'C', 3),
    ('B', 'F', 1),
    ('C', 'E', 3),
    ('D', 'E', 3),
    ('E', 'F', 1),
    ('F', 'C', 3),
    ('F', 'D', 1)
]
G.add_weighted_edges_from(edges)

# Define shortest path edges based on Dijkstra's result
shortest_paths = [
    ('A', 'B'),
    ('B', 'C'),
    ('B', 'F'),
    ('F', 'D'),
    ('D', 'E')
]

# Set up the layout for the graph
pos = nx.spring_layout(G, seed=42)  # Using spring layout for better visualization

# Draw the full graph with edges
plt.figure(figsize=(8, 6))
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="lightblue", font_size=12, font_weight="bold", arrowsize=20)

# Highlight the edges that are part of the shortest path tree
path_edges = set(shortest_paths)
edge_colors = ['green' if (u, v) in path_edges else 'gray' for u, v in G.edges()]

# Draw the graph again with highlighted shortest path tree edges
nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=2, alpha=0.7)

# Add edge labels (weights)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)

# Title
plt.title("Graph Visualization of Shortest Path Tree (Dijkstra's Algorithm)", fontsize=14)

# Show the plot
plt.show()
