# Use the official Python image (slim version for smaller size)
FROM python:3.10-slim

# Set working directory inside the container
WORKDIR /app

# Install required Google Cloud client libraries
RUN pip install --no-cache-dir google-cloud-pubsub google-cloud-bigquery

# Copy application code into the container
COPY main.py .

# Copy service account key file into the container
COPY key.json /app/key.json

# Set the environment variable for ADC credentials
ENV GOOGLE_APPLICATION_CREDENTIALS="/app/key.json"

# Set the project ID (optional, can also be passed at runtime)
ENV GCP_PROJECT="global-song-473308-u1"

# Run the application
CMD ["python", "main.py"]

