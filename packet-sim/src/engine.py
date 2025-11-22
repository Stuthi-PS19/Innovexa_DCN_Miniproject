from .model import Packet
import time

class Simulator:
    def __init__(self):
        self.routers = {}
        self.links = []
        self.event_queue = []

    # --------------------- Network Setup ---------------------
    def add_router(self, router):
        self.routers[router.id] = router

    def add_link(self, link):
        self.links.append(link)
        # update routers
        self.routers[link.a].add_neighbour(link.b, link.cost)
        self.routers[link.b].add_neighbour(link.a, link.cost)

    # --------------------- Simulation -------------------------
    def inject_packet(self, src, dest, payload="Hello"):
        pkt = Packet(src, dest, payload)
        self.event_queue.append((src, pkt))

    def send_packet(self, current_router_id, packet):
        router = self.routers[current_router_id]

        next_hop = router.get_next_hop(packet.dest)
        if next_hop is None:
            print(f"❌ No route from {current_router_id} to {packet.dest}")
            return

        print(f"📦 {packet} forwarded: {current_router_id} → {next_hop}")
        self.event_queue.append((next_hop, packet))

    def start(self):
        print("\n🚀 Simulation Started")
        print("---------------------------\n")

        # Inject a sample packet for demo
        self.inject_packet(1, 4, "Demo packet")

        # Process events until queue empty
        while self.event_queue:
            node_id, pkt = self.event_queue.pop(0)
            pkt.ttl -= 1

            if pkt.ttl <= 0:
                print("💀 Packet dropped (TTL expired)")
                continue

            if node_id == pkt.dest:
                print(f"🎉 Packet reached destination {pkt.dest}!")
                print("----------------------------------\n")
                return

            self.send_packet(node_id, pkt)
            time.sleep(0.5)

        print("⚠️ Simulation ended with no packet arrival.\n")
