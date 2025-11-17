import networkx as nx
import matplotlib.pyplot as plt


class UnionFind:
    """A Union-Find (Disjoint Set Union) data structure."""

    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.count = len(vertices)

    def find(self, i):
        """Finds the root of the set containing element i."""
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])  # Path compression
        return self.parent[i]

    def union(self, i, j):
        """Unions the set containing i and the set containing j."""
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j
            self.count -= 1
            return True  # Union occurred
        return False  # No union (already connected)


def kruskals_algorithm(edges_data):
    """
    Executes Kruskal's algorithm on the given edges.
    """
    sorted_edges = sorted(edges_data, key=lambda x: (x[0], x[1], x[2]))

    vertices = set()
    for weight, u, v in sorted_edges:
        vertices.add(u)
        vertices.add(v)

    uf = UnionFind(vertices)
    mst_edges = []

    print(f"Initial Vertices: {sorted(list(vertices))}")
    print("Execution Log:")

    for weight, u, v in sorted_edges:
        if uf.union(u, v):
            mst_edges.append((u, v, weight))
            print(f"  Adding edge {u}-{v} (Weight {weight}).")
        else:
            print(f"  Discarding edge {u}-{v} (Weight {weight}). Forms a cycle.")

    print("\nAlgorithm complete.")
    return mst_edges, vertices


def plot_graph(original_edges, mst_edges, vertices):
    """
    Plots the original graph and highlights the MST edges.
    """
    G = nx.Graph()
    for weight, u, v in original_edges:
        G.add_edge(u, v, weight=weight)

    # Define positions for consistent layout
    pos = nx.spring_layout(G, seed=7)

    plt.figure(figsize=(10, 7))
    plt.title("Kruskal's Algorithm: Original Graph and MST Highlighted")

    # Draw all edges (original graph)
    all_edges_tuples = [(u, v) for _, u, v in original_edges]
    nx.draw_networkx_edges(G, pos, edgelist=all_edges_tuples, edge_color='gray', alpha=0.5)

    # Highlight MST edges
    mst_edges_tuples = [(u, v) for u, v, _ in mst_edges]
    nx.draw_networkx_edges(G, pos, edgelist=mst_edges_tuples, edge_color='red', width=2)

    # Draw nodes and labels
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=500)
    nx.draw_networkx_labels(G, pos, font_size=12, font_family='sans-serif')

    # Add edge weights as labels
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_color='darkgreen')

    plt.axis('off')
    plt.show()


# Edge data provided in the prompt: (Weight, Vertex U, Vertex V)
edges_input_for_plotting = [
    (11, 'A', 'B'), (8, 'A', 'C'), (4, 'A', 'D'), (13, 'A', 'M'),
    (4, 'B', 'C'), (9, 'B', 'M'), (12, 'B', 'G'),
    (5, 'C', 'M'),
    (3, 'D', 'F'), (1, 'D', 'M'), (6, 'D', 'E'),
    (5, 'E', 'F'), (9, 'E', 'M'), (2, 'E', 'J'),
    (3, 'F', 'M'),
    (1, 'J', 'M'), (5, 'J', 'K'), (8, 'J', 'L'),
    (10, 'K', 'M'), (3, 'K', 'L'), (8, 'K', 'H'),
    (9, 'L', 'M'),
    (2, 'H', 'M'), (10, 'H', 'I'), (1, 'H', 'G'),
    (5, 'G', 'M'), (8, 'G', 'I'),
    (7, 'I', 'M')
]

# Run Kruskal's algorithm
mst, all_vertices = kruskals_algorithm(edges_input_for_plotting)

# Display final results
print("\n--- Final Minimum Spanning Tree ---")
for u, v, weight in mst:
    print(f"Edge: {u}-{v} (Weight: {weight})")
total_weight = sum(e[2] for e in mst)
print(f"Total Weight of MST: {total_weight}")

# Plot the graph
plot_graph(edges_input_for_plotting, mst, all_vertices)
