import json
import time
import random
from datetime import datetime, timezone
from google.cloud import pubsub_v1

# Configuration
PROJECT_ID = "global-song-473308-u1"         # Replace with your GCP project ID
TOPIC_ID = "sensor-data"                     # Pub/Sub topic name

# Create Pub/Sub publisher client
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

# Simulated device IDs
DEVICE_IDS = [f"sensor-{i: 03d}" for i in range(1, 6)]  # 5 devices

# Helper to generate sensor readings


def generate_reading():
    voltage = round(random.uniform(215, 245), 2)  # Simulate voltage with occasional over/undervoltage
    if random.random() < 0.05:
        current = round(random.uniform(12, 20), 2)  # Occasional overload
    else:
        current = round(random.uniform(3, 9), 2)
    return voltage, current

print(f"🚀 Starting sensor simulation to topic: {topic_path}")
try:
    while True:
        device_id = random.choice(DEVICE_IDS)
        voltage, current = generate_reading()
        timestamp = datetime.now(timezone.utc).isoformat()

        payload = {
            "device_id": device_id,
            "ts": timestamp,
            "voltage": voltage,
            "current": current
        }

        # Convert to JSON and publish
        message_json = json.dumps(payload).encode("utf-8")
        future = publisher.publish(topic_path, message_json)
        future.result()  # Block until the message is published

        print(f"✅ Published: {payload}")
        time.sleep(1)  # Adjust rate as needed
except KeyboardInterrupt:
    print("🛑 Simulation stopped by user.")

