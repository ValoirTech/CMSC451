import networkx as nx
import matplotlib.pyplot as plt

# Directed edge list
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

# Initialize DFS variables
start_time = {}
finish_time = {}
visited = set()
parent = {}
edge_types = {}

time = [0]  # Use a list to keep track of time (mutable)


def dfs(v):
    try:
        visited.add(v)
        time[0] += 1
        start_time[v] = time[0]
        print(f"Start time of {v}: {start_time[v]}")

        # Explore all the neighbors
        for neighbor in sorted(G.neighbors(v)):  # Sorted for alphabetical order
            try:
                if neighbor not in visited:
                    parent[neighbor] = v
                    edge_types[(v, neighbor)] = 'Tree'
                    print(f"Tree edge: ({v}, {neighbor})")
                    dfs(neighbor)
                else:
                    # Edge classification after fully processing the node
                    if neighbor not in finish_time:  # Back edge: If the neighbor is visited but not finished
                        edge_types[(v, neighbor)] = 'Back'
                        print(f"Back edge: ({v}, {neighbor})")
                    elif start_time[v] < start_time[neighbor] < finish_time[v]:  # Forward edge
                        edge_types[(v, neighbor)] = 'Forward'
                        print(f"Forward edge: ({v}, {neighbor})")
                    else:  # Cross edge
                        edge_types[(v, neighbor)] = 'Cross'
                        print(f"Cross edge: ({v}, {neighbor})")
            except Exception as e:
                print(f"Error processing edge ({v}, {neighbor}): {e}")

        time[0] += 1
        finish_time[v] = time[0]
        print(f"Finish time of {v}: {finish_time[v]}")

    except Exception as e:
        print(f"Error processing vertex {v}: {e}")


# Start DFS from node 'A'
try:
    dfs('A')
except Exception as e:
    print(f"Error during DFS: {e}")

# Print the discovery and finishing times
try:
    print("\nVertex Start and Finish Times:")
    for vertex in sorted(G.nodes()):
        print(f"{vertex}: Start = {start_time[vertex]}, Finish = {finish_time[vertex]}")
except Exception as e:
    print(f"Error printing start/finish times: {e}")

# Print edge types
try:
    print("\nEdge Types:")
    for edge in sorted(edge_types):
        print(f"{edge}: {edge_types[edge]}")
except Exception as e:
    print(f"Error printing edge types: {e}")

# To visualize the DFS traversal tree, we need to extract the tree edges
try:
    tree_edges = [edge for edge, etype in edge_types.items() if etype == 'Tree']

    # Plot the graph with the DFS traversal tree highlighted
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
        edge_color="lightgray",
        arrows=True
    )

    # Highlight the DFS tree edges in red
    nx.draw_networkx_edges(
        G, pos, edgelist=tree_edges,
        edge_color="red", width=2, arrows=True
    )

    # Add title to the plot
    plt.title("Directed Graph with DFS Traversal Tree Highlighted")
    plt.show()

except Exception as e:
    print(f"Error during graph visualization: {e}")
