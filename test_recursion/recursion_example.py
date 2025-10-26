import matplotlib.pyplot as plt
import networkx as nx


def create_recursion_tree(n):
    # Create a graph
    G = nx.DiGraph()

    # Helper function to recursively create the tree structure
    def add_edges(G, start, end, level=0, pos=None, node_label=None):
        if start == end:
            G.add_node(f"({start},{end})", pos=(level, start), label=str(start))
            return
        mid = (start + end) // 2
        # Add current node
        G.add_node(f"({start},{end})", pos=(level, start), label=str((start, end)))
        if pos is None:
            pos = {}
        pos[f"({start},{end})"] = (level, start)

        # Recurse left and right
        left_child = f"({start},{mid})"
        right_child = f"({mid + 1},{end})"
        G.add_edge(f"({start},{end})", left_child)
        G.add_edge(f"({start},{end})", right_child)

        # Recurse on left
        add_edges(G, start, mid, level + 1, pos, left_child)
        # Recurse on right
        add_edges(G, mid + 1, end, level + 1, pos, right_child)

    # Initialize the recursion from 0 to n-1
    add_edges(G, 0, n - 1)

    return G


# Create the recursion tree for n = 12
n = 12
G = create_recursion_tree(n)

# Get positions of the nodes
pos = nx.get_node_attributes(G, 'pos')
labels = nx.get_node_attributes(G, 'label')

# Draw the graph
plt.figure(figsize=(12, 8))
nx.draw(G, pos, with_labels=True, labels=labels, node_size=2000, node_color='skyblue', font_size=10, font_weight='bold',
        edge_color='gray')
plt.title(f"Recursion Tree for sumSquares (n={n})")
plt.show()
