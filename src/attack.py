import random
UAVS = [f"UAV_{i}" for i in range(1, 11)]

GRAYHOLE_NODE = random.choice(UAVS)

remaining_nodes = [
    node
    for node in UAVS
    if node != GRAYHOLE_NODE
]

ROUTE_POISON_NODE = random.choice(
    remaining_nodes
)

print(
    f"Grayhole Node: {GRAYHOLE_NODE}"
)

print(
    f"Route Poisoning Node: {ROUTE_POISON_NODE}"
)

def apply_attack(packet):

    # Default values
    packet["status"] = "Forwarded"
    packet["route_status"] = "Normal"

    # Grayhole Attack
    if packet["source"] == GRAYHOLE_NODE:

        if random.random() < 0.55:
            packet["status"] = "Dropped"

    # Route Poisoning Attack
    if packet["source"] == ROUTE_POISON_NODE:

        if random.random() < 0.40:
            packet["route_status"] = "Poisoned"

    return packet