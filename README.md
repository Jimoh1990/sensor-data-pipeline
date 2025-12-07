# 📦 Sensor Data Pipeline on GCP

This project simulates sensor data, detects anomalies, and stores the results in BigQuery — all running on Google Kubernetes Engine (GKE) using Pub/Sub and Dockerized Python apps.

---

## 📌 Features

* Simulated sensor data generator (`simulator.py`)
* Anomaly detection & storage app (`main.py`)
* Real-time ingestion via **Google Pub/Sub**
* Storage in **BigQuery**
* Deployed on **Google Kubernetes Engine (GKE)**

---

## 🧱 Architecture Diagram

```
┌─────────────┐
│ simulator.py│
└─────┬───────┘
      │ Publishes
      ▼
┌────────────────────┐
│ Google Cloud Pub/Sub│
└─────┬──────────────┘
      │ Subscribes
      ▼
┌─────────────┐
│ main.py     │  ← GKE Deployment (Docker)
└─────┬───────┘
      │ Writes to
      ▼
┌──────────────┐
│ BigQuery     │
└──────────────┘
```

---

## 🚀 How to Run

### 1. Build and Push Docker Image

```bash
docker build -t gcr.io/YOUR_PROJECT_ID/sensor-consumer:v1 .
docker push gcr.io/YOUR_PROJECT_ID/sensor-consumer:v1
```

### 2. Deploy to GKE

```bash
kubectl apply -f deployment.yaml
```

### 3. Run Simulator Locally

```bash
python simulator.py
```

---

## 📂 File Structure

```
sensor-data-pipeline/
├── Dockerfile
├── deployment.yaml
├── main.py
├── simulator.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📄 requirements.txt

```text
google-cloud-pubsub
google-cloud-bigquery
```

---

## 🛠 Makefile (Optional)

```makefile
run:
	python simulator.py

build:
	docker build -t gcr.io/YOUR_PROJECT_ID/sensor-consumer:v1 .

push:
	docker push gcr.io/YOUR_PROJECT_ID/sensor-consumer:v1

deploy:
	kubectl apply -f deployment.yaml
```

---

## 🔐 .gitignore

```gitignore
key.json
__pycache__/
*.pyc
```

---

## 🏷 Recommended GitHub Tags

```
gcp, kubernetes, bigquery, pubsub, devops, data-pipeline, python, docker
```

---

## ✅ What This Project Demonstrates

* Cloud-native design with containerization
* Real-time data ingestion and processing
* Integration of multiple GCP services
* Deployment and logging via Kubernetes
* Clean, modular Python code with linting

