"""
Distance-Vector Routing using Bellman-Ford Algorithm.
Routers exchange vectors iteratively until convergence.

Used For: RIP-like routing
"""

import math
from collections import defaultdict

def compute_distance_vector_routing(sim, max_iters=100, poison_reverse=False):
    """
    Compute DV routing tables iteratively.

    Parameters:
        sim (Simulator): Contains routers + links
        max_iters (int): Limit iteration count
        poison_reverse (bool): Use loop prevention

    Returns:
        bool: True if converged
    """
    nodes = list(sim.routers.keys())
    dist = {r: {} for r in nodes}

    # Initial cost to itself
    for r in nodes:
        dist[r][r] = (0, r)

    # Read neighbor costs from links
    neighbor_costs = defaultdict(dict)
    for link in sim.links:
        if not getattr(link, "active", True):
            continue
        neighbor_costs[link.a][link.b] = link.cost
        neighbor_costs[link.b][link.a] = link.cost

    # Initialize neighbors distances
    for r in nodes:
        for nb, cost in neighbor_costs[r].items():
            dist[r][nb] = (cost, nb)

    # Iterative Bellman-Ford
    for _ in range(max_iters):
        changed = False

        # Make a copy of advertised vectors
        advertisements = {
            r: {dst: (c, nh) for dst, (c, nh) in dist[r].items()}
            for r in nodes
        }

        # Update using neighbor vectors
        for r in nodes:
            for nb, link_cost in neighbor_costs[r].items():
                adv = advertisements.get(nb, {})
                for dst, (nb_cost, nb_next) in adv.items():

                    # Poison reverse
                    if poison_reverse and nb_next == r:
                        advertised_cost = math.inf
                    else:
                        advertised_cost = nb_cost

                    candidate = link_cost + advertised_cost
                    current = dist[r].get(dst, (math.inf, None))[0]

                    if candidate < current:
                        dist[r][dst] = (candidate, nb)
                        changed = True

        if not changed:
            break  # Converged

    # Build forwarding table
    for r in nodes:
        sim.routers[r].routing_table = {
            dst: nh for dst, (_, nh) in dist[r].items() if nh is not None
        }

    return not changed
