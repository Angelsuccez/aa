import pandas as pd
import random
import os

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# Example threat types
threat_types = ["SQL Injection", "DDoS", "Brute Force", "Phishing", "Malware", "Normal Traffic"]

# Generate dummy logs
logs = []
for i in range(500):
    log = {
        "timestamp": f"2025-09-08 12:{i%60:02d}:{random.randint(0,59):02d}",
        "source_ip": f"192.168.1.{random.randint(1,255)}",
        "destination_ip": f"10.0.0.{random.randint(1,255)}",
        "threat_type": random.choice(threat_types),
        "severity": random.choice(["Low", "Medium", "High", "Critical"]),
        "status": random.choice(["Detected", "Blocked", "Mitigated"])
    }
    logs.append(log)

df = pd.DataFrame(logs)
df.to_csv("data/threat_logs.csv", index=False)

print("✅ Threat logs saved in data/threat_logs.csv")
