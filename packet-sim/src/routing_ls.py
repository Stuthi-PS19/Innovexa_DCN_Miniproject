"""
Link-State Routing using Dijkstra Algorithm.
Builds shortest-path forwarding tables for each router.

Used For: OSPF-like routing
"""

import networkx as nx

def compute_link_state_routing(sim):
    """
    Compute routing tables using Dijkstra (link-state style).

    Parameters:
        sim (Simulator): Contains:
            routers (dict): id -> Router
            links (list): Link objects with .a, .b, .cost, .active
    """
    # Create directed weighted graph
    G = nx.DiGraph()

    # Add routers as nodes
    for rid in sim.routers:
        G.add_node(rid)

    # Add active links with costs
    for link in sim.links:
        if not getattr(link, "active", True):
            continue
        # Bidirectional graph
        G.add_edge(link.a, link.b, weight=link.cost)
        G.add_edge(link.b, link.a, weight=link.cost)

    # Run Dijkstra from each router
    for src in sim.routers:
        try:
            dist, paths = nx.single_source_dijkstra(G, src, weight="weight")
        except Exception:
            paths = {}

        router = sim.routers[src]
        router.routing_table = {}

        for dst in sim.routers:
            if dst == src:
                router.routing_table[dst] = src
                continue

            if dst not in paths:
                continue  # unreachable

            path = paths[dst]
            if len(path) > 1:
                router.routing_table[dst] = path[1]

    return True
