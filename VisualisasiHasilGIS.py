import networkx as nx
import matplotlib.pyplot as plt

def visualize_graph():
    edges = [
        ('S', 'A', 4), ('S', 'B', 10),
        ('A', 'B', 5), ('A', 'C', 12),
        ('B', 'C', 3), ('B', 'D', 11),
        ('C', 'D', 2), ('C', 'E', 7),
        ('D', 'E', 6)
    ]

    shortest_path_edges = [
        ('S', 'A'), ('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E')
    ]

    G = nx.DiGraph()
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    pos = {
        'S': (0, 1),
        'A': (1, 2),
        'B': (1, 0),
        'C': (2, 1),
        'D': (3, 2),
        'E': (3, 0)
    }

    plt.figure(figsize=(10, 6))

    nx.draw_networkx_nodes(
        G, pos,
        node_size=800,
        node_color='lightblue',
        edgecolors='black'
    )
    nx.draw_networkx_labels(
        G, pos,
        font_size=12,
        font_weight='bold'
    )

    nx.draw_networkx_edges(
        G, pos,
        edgelist=edges,
        width=1.5,
        alpha=0.5,
        edge_color='gray',
        arrowstyle='->',
        arrowsize=20
    )

    nx.draw_networkx_edges(
        G, pos,
        edgelist=shortest_path_edges,
        width=2.5,
        edge_color='red',
        arrowstyle='->',
        arrowsize=20
    )

    edge_labels = {(u, v): d['weight'] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=edge_labels,
        font_size=10,
        label_pos=0.4
    )

    plt.title(
        "Visualisasi Rute Terpendek Logistik (Dijkstra Algorithm)\nMerah = Jalur Optimal",
        fontsize=14
    )
    plt.axis('off')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    visualize_graph()
