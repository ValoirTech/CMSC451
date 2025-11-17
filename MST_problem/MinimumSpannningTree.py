import networkx as nx
import matplotlib.pyplot as plt

# Define the edges and their weights as a list of tuples (node1, node2, weight)
edges = [
    ('F', 'I', 5),
    ('F', 'A', 7),
    ('F', 'E', 6),
    ('A', 'D', 2),
    ('A', 'G', 3),
    ('G', 'D', 6),
    ('G', 'H', 7),
    ('D', 'C', 1),
    ('H', 'C', 2),
    ('I', 'G', 4),
    ('I', 'H', 6),
    ('I', 'E', 2),
    ('E', 'B', 1),
    ('B', 'H', 3),
    ('B', 'C', 5)
]

# Create an empty graph
G = nx.Graph()

# Add edges to the graph
G.add_weighted_edges_from(edges)

# List of edges in the MST (from the solution above)
mst_edges = [
    ('F', 'I'),
    ('I', 'E'),
    ('E', 'B'),
    ('B', 'H'),
    ('H', 'C'),
    ('C', 'D'),
    ('D', 'A'),
    ('A', 'G')
]

# Create a layout for the nodes (positions of nodes in the plot)
pos = nx.spring_layout(G, seed=42)  # Fixed seed for reproducibility

# Plot the full graph
plt.figure(figsize=(10, 8))
nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue', alpha=0.7)
nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold', font_color='black')
nx.draw_networkx_edges(G, pos, width=1.0, alpha=0.6, edge_color='gray')

# Highlight the edges in the MST
nx.draw_networkx_edges(G, pos, edgelist=mst_edges, width=3, alpha=0.7, edge_color='red')

# Draw edge labels (weights)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)

# Title and plot the graph
plt.title("Graph with Prim's Minimum Spanning Tree (MST)", fontsize=16)
plt.axis('off')  # Turn off the axis
plt.show()
