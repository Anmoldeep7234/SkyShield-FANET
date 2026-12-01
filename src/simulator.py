import random
import pandas as pd
import os
from datetime import datetime
from math import radians, sin, cos, sqrt, atan2

# ==========================================
# UAV CLASS
# ==========================================

class UAVNode:

    def __init__(
        self,
        node_id,
        latitude,
        longitude,
        altitude
    ):

        self.node_id = node_id
        self.latitude = latitude
        self.longitude = longitude
        self.altitude = altitude

# ==========================================
# UAV NETWORK
# ==========================================

nodes = [

    UAVNode(
        "UAV_1",
        43.7315,
        -79.7624,
        120
    ),

    UAVNode(
        "UAV_2",
        43.7450,
        -79.7000,
        130
    ),

    UAVNode(
        "UAV_3",
        43.7200,
        -79.7300,
        115
    ),

    UAVNode(
        "UAV_4",
        43.7600,
        -79.7800,
        150
    ),

    UAVNode(
        "UAV_5",
        43.7100,
        -79.7500,
        140
    ),

    UAVNode(
        "UAV_6",
        43.7350,
        -79.7950,
        125
    ),

    UAVNode(
        "UAV_7",
        43.7500,
        -79.7400,
        135
    ),

    UAVNode(
        "UAV_8",
        43.7700,
        -79.7100,
        145
    ),

    UAVNode(
        "UAV_9",
        43.7250,
        -79.7700,
        118
    ),

    UAVNode(
        "UAV_10",
        43.7420,
        -79.7200,
        122
    )

]

# Current UAV Locations (helper)

def get_current_uav_locations():

    locations = []

    for node in nodes:

        locations.append({
            "node_id": node.node_id,
            "latitude": node.latitude,
            "longitude": node.longitude,
            "altitude": node.altitude
        })

    return locations
# ==========================================
# DISTANCE CALCULATION
# ==========================================

def calculate_distance(
    lat1,
    lon1,
    lat2,
    lon2
):

    R = 6371

    dlat = radians(
        lat2 - lat1
    )

    dlon = radians(
        lon2 - lon1
    )

    a = (
        sin(dlat/2)**2 +
        cos(radians(lat1)) *
        cos(radians(lat2)) *
        sin(dlon/2)**2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1-a)
    )

    distance = R * c

    return round(
        distance,
        2
    )

# ==========================================
# UAV MOBILITY
# ==========================================

def move_uav(node):

    node.latitude += random.uniform(
        -0.001,
        0.001
    )

    node.longitude += random.uniform(
        -0.001,
        0.001
    )

# ==========================================
# PACKET GENERATION
# ==========================================

def generate_packet():

    # Simulate UAV movement

    for node in nodes:
        move_uav(node)

    source = random.choice(
        nodes
    )

    destination = random.choice(
        nodes
    )

    while source == destination:

        destination = random.choice(
            nodes
        )

    distance = calculate_distance(

        source.latitude,
        source.longitude,

        destination.latitude,
        destination.longitude

    )

    packet = {

    "timestamp":
        datetime.now(),

    "source":
        source.node_id,

    "destination":
        destination.node_id,

    "src_latitude":
        round(
            source.latitude,
            6
        ),

    "src_longitude":
        round(
            source.longitude,
            6
        ),

    "dst_latitude":
        round(
            destination.latitude,
            6
        ),

    "dst_longitude":
        round(
            destination.longitude,
            6
        ),

    "altitude":
        source.altitude,

    "distance_km":
        distance,

    "hop_count":
        random.randint(
            1,
            5
        ),

    "packet_size":
        random.randint(
            100,
            1500
        ),

    "delay":
        round(
            random.uniform(
                1,
                20
            ),
            2
        ),

    "status":
        random.choice(
            [
                "Forwarded",
                "Forwarded",
                "Forwarded",
                "Dropped"
            ]
        ),

    "route_status":
        random.choice(
            [
                "Normal",
                "Normal",
                "Normal",
                "Poisoned"
            ]
        ),

    "Attack":
        random.choice(
            [
                0,
                0,
                0,
                0,
                1
            ]
        )
}

    return packet
# ==========================================
# DATASET GENERATION
# ==========================================

def generate_dataset(num_packets=1000):

    packets = []

    for _ in range(num_packets):
        packets.append(generate_packet())

    df = pd.DataFrame(packets)

    os.makedirs("data", exist_ok=True)

    df.to_csv("data/fanet_dataset.csv", index=False)

    df.to_csv("data/telemetry.csv", index=False)

    attacks = df[
        df["Attack"] == 1
    ]

    attacks.to_csv(
        "data/detected_attacks.csv",
        index=False
    )

    quarantine = attacks[
        ["source"]
    ].drop_duplicates()

    quarantine.columns = [
        "node_id"
    ]

    quarantine.to_csv(
        "data/quarantine_nodes.csv",
        index=False
    )

    attacks.to_csv(
        "data/security_report.csv",
        index=False
    )

    print("All data files regenerated")