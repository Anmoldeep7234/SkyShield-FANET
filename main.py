from src.simulator import generate_packet
from src.attack import (
    apply_attack,
    GRAYHOLE_NODE,
    ROUTE_POISON_NODE
)
from src.packet_capture import save_packet

TOTAL_PACKETS = 1000

forwarded = 0
dropped = 0
poisoned = 0

print("=" * 60)
print("SkyShield FANET Security System")
print("=" * 60)

print(
    f"\nGrayhole Node Selected : {GRAYHOLE_NODE}"
)

print(
    f"Route Poisoning Node Selected : {ROUTE_POISON_NODE}"
)

print("\nSimulation Started...\n")

for i in range(TOTAL_PACKETS):

    packet = generate_packet()

    packet = apply_attack(packet)

    save_packet(packet)

    if packet["status"] == "Forwarded":

        forwarded += 1

    else:

        dropped += 1

    if packet["route_status"] == "Poisoned":

        poisoned += 1

print("\n===== RESULTS =====")

print(
    "Packets Generated :",
    TOTAL_PACKETS
)

print(
    "Forwarded Packets :",
    forwarded
)

print(
    "Dropped Packets   :",
    dropped
)

print(
    "Poisoned Routes   :",
    poisoned
)

print("\nSimulation Completed Successfully")