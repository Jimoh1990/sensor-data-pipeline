import json
import os
from google.cloud import pubsub_v1, bigquery

# Load environment variables (set in Kubernetes deployment or Dockerfile)
PROJECT_ID = os.environ.get("GCP_PROJECT", "global-song-473308-u1")
SUBSCRIPTION_ID = os.environ.get("PUBSUB_SUB", "sensor-data-sub")
BQ_DATASET = os.environ.get("BQ_DATASET", "sensor_data")
BQ_TABLE = os.environ.get("BQ_TABLE", "readings")

# Define voltage and current thresholds for anomaly detection
VOLTAGE_MIN, VOLTAGE_MAX = 220.0, 240.0  # acceptable voltage range (V)
CURRENT_MAX = 10.0  # maximum acceptable current (A)

# Initialize Pub/Sub subscriber and BigQuery client
subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(PROJECT_ID, SUBSCRIPTION_ID)

bq_client = bigquery.Client(project=PROJECT_ID)
table_ref = f"{PROJECT_ID}.{BQ_DATASET}.{BQ_TABLE}"

def process_message(message: pubsub_v1.subscriber.message.Message):
    try:
        data = json.loads(message.data.decode("utf-8"))
    except json.JSONDecodeError:
        print("⚠️ Received malformed message. Dropping.")
        message.ack()
        return

    device_id = data.get("device_id")
    ts = data.get("ts")
    voltage = float(data.get("voltage", 0))
    current = float(data.get("current", 0))

    anomaly = False
    reason = ""

    if not (VOLTAGE_MIN <= voltage <= VOLTAGE_MAX):
        anomaly = True
        reason = "Overvoltage" if voltage > VOLTAGE_MAX else "Undervoltage"
    if current > CURRENT_MAX:
        anomaly = True
        reason = (reason + " & " if reason else "") + "Overcurrent"

    row = {
        "device_id": device_id,
        "ts": ts,
        "voltage": voltage,
        "current": current,
        "anomaly": anomaly,
        "reason": reason
    }

    errors = bq_client.insert_rows_json(table_ref, [row])
    if errors:
        print(f"❌ BigQuery insert failed: {errors}")
    else:
        print(f"✅ Inserted: {device_id} @ {ts} | Anomaly: {anomaly} {reason}")

    message.ack()

if __name__ == "__main__":
    print(f"🚀 Subscribing to {subscription_path} ...")
    future = subscriber.subscribe(subscription_path, callback=process_message)

    try:
        future.result()  # Keeps main thread alive
    except KeyboardInterrupt:
        future.cancel()
        print("🛑 Stopped subscriber.")
