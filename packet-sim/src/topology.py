import json
from .model import Router, Link

def load_topology(simulator, json_path):
    """
    Load network topology from JSON and add to simulator.
    """

    with open(json_path, "r") as file:
        data = json.load(file)

    # Create Routers
    for node in data["nodes"]:
        r = Router(node["id"])
        simulator.add_router(r)

    # Create Links
    for link in data["links"]:
        a = link["a"]
        b = link["b"]
        cost = link.get("cost", 1)
        delay = link.get("delay", 1.0)
        simulator.add_link(Link(a, b, cost, delay))

    print(f"Topology loaded from {json_path}")


def sample_topology(simulator):
    """
    Use if no JSON file is provided. (Fallback)
    """
    import networkx as nx

    # Simple 4 node graph
    simulator.add_router(Router(1))
    simulator.add_router(Router(2))
    simulator.add_router(Router(3))
    simulator.add_router(Router(4))

    simulator.add_link(Link(1, 2, cost=1))
    simulator.add_link(Link(2, 3, cost=1))
    simulator.add_link(Link(3, 4, cost=1))
    simulator.add_link(Link(1, 4, cost=5))
