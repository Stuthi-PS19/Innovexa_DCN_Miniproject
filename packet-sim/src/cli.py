import sys
from src.engine import Simulator
from src.topology import load_topology, sample_topology
from src.routing_ls import compute_link_state_routing
from src.routing_dv import compute_distance_vector_routing

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m src.cli <topology.json> <ls|dv>")
        return

    topo_file = sys.argv[1]
    mode = sys.argv[2].lower()

    # Create simulator
    sim = Simulator()

    # Load topology
    try:
        load_topology(sim, topo_file)
    except FileNotFoundError:
        print("⚠️ No valid topology provided, using sample topology.")
        sample_topology(sim)

    # Select routing algorithm
    if mode == "ls":
        compute_link_state_routing(sim)
        print("📌 Routing computed using LINK-STATE (Dijkstra)")
    elif mode == "dv":
        compute_distance_vector_routing(sim)
        print("📌 Routing computed using DISTANCE-VECTOR (Bellman-Ford)")
    else:
        print("❌ Unknown mode. Use: ls or dv")
        return

    # Print routing table
    print("\n📍 Routing Tables:")
    print("----------------------------")
    for rid, router in sim.routers.items():
        print(f"Router {rid}: {router.routing_table}")

    # Start simulation of a sample packet
    sim.start()

if __name__ == "__main__":
    main()
