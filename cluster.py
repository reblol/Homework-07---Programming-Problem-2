import dsc40graph


def cluster(graph, weights, level):
    """
    Computes the clusters of a weighted undirected graph at a given level.
    A cluster is a connected component after removing all edges with weight < level.

    Args:
        graph:   a dsc40graph.UndirectedGraph
        weights: a function weights(u, v) -> float giving the weight of edge (u,v)
        level:   threshold; only edges with weight >= level are kept

    Returns:
        A frozenset of frozensets, where each inner frozenset is one cluster (connected
        component in the subgraph of edges with weight >= level).

    Runtime: Theta(V + E)  — each node and edge is visited at most once.
    Note: the graph is never modified and no copy is created.
    """
    visited = set()
    clusters = []

    for start in graph.nodes:
        if start in visited:
            continue

        # BFS/DFS to find this connected component using only heavy edges
        component = set()
        stack = [start]

        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            component.add(node)

            for neighbor in graph.neighbors(node):
                if neighbor not in visited and weights(node, neighbor) >= level:
                    stack.append(neighbor)

        clusters.append(frozenset(component))

    return frozenset(clusters)
