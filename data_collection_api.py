"""
SpaceX Data Collection via REST API
GitHub: https://github.com/yourusername/spacex-capstone
"""
import requests
import pandas as pd
import numpy as np

# SpaceX API endpoint
url = "https://api.spacexdata.com/v4/launches"

# Fetch data
response = requests.get(url)
print(f"Status Code: {response.status_code}")

# Parse JSON
data = response.json()
print(f"Total launches retrieved: {len(data)}")

# Extract relevant fields
launch_records = []
for launch in data:
    record = {
        'FlightNumber': launch.get('flight_number'),
        'Date': launch.get('date_utc'),
        'BoosterVersion': launch.get('rocket'),
        'PayloadMass': launch.get('payloads'),
        'Orbit': launch.get('orbit'),
        'LaunchSite': launch.get('launchpad'),
        'Success': launch.get('success'),
        'Details': launch.get('details')
    }
    launch_records.append(record)

df = pd.DataFrame(launch_records)
print(df.head())

# Save to CSV
df.to_csv("dataset_part_1.csv", index=False)
print("Data saved to dataset_part_1.csv")
