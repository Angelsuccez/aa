import pandas as pd
import os
import random

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# Create dummy CICIDS-like dataset
data = {
    "Flow_Duration": [random.randint(1000, 50000) for _ in range(200)],
    "Tot_Fwd_Pkts": [random.randint(1, 1000) for _ in range(200)],
    "Tot_Bwd_Pkts": [random.randint(1, 1000) for _ in range(200)],
    "Fwd_Packet_Length_Mean": [random.uniform(10, 500) for _ in range(200)],
    "Bwd_Packet_Length_Mean": [random.uniform(10, 500) for _ in range(200)],
    "Protocol": [random.choice(["TCP", "UDP", "ICMP"]) for _ in range(200)],
    "Label": [random.choice(["BENIGN", "DDoS", "PortScan", "Bot", "Infiltration"]) for _ in range(200)],
}

df = pd.DataFrame(data)
df.to_csv("data/cicids2017_sample.csv", index=False)

print("✅ Sample dataset created at data/cicids2017_sample.csv")
