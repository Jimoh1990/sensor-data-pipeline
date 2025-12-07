#!/usr/bin/env python3

from google.cloud import bigquery

client = bigquery.Client()

schema = [
    bigquery.SchemaField("device_id", "STRING"),
    bigquery.SchemaField("ts", "TIMESTAMP"),
    bigquery.SchemaField("voltage", "FLOAT"),
    bigquery.SchemaField("current", "FLOAT"),
    bigquery.SchemaField("anomaly", "BOOL"),
    bigquery.SchemaField("reason", "STRING"),
]

table_id = "global-song-473308-u1.sensor_data.readings"

table = bigquery.Table(table_id, schema=schema)
table = client.create_table(table, exists_ok=True)

