"""
SpaceX Data Wrangling & Preprocessing
GitHub: https://github.com/yourusername/spacex-capstone
"""
import pandas as pd
import numpy as np

# Load datasets
df1 = pd.read_csv("dataset_part_1.csv")
df2 = pd.read_csv("dataset_part_2.csv")

# Combine datasets
df = pd.concat([df1, df2], ignore_index=True)

# Handle missing values
print("Missing values before cleaning:")
print(df.isnull().sum())

# Fill missing payload mass with median
df['PayloadMass'] = df['PayloadMass'].fillna(df['PayloadMass'].median())

# Create landing outcome label (1 = success, 0 = failure)
# Based on 'Outcome' column
df['Class'] = df['Outcome'].apply(
    lambda x: 1 if x in ['True Ocean', 'True RTLS', 'True ASDS'] else 0
)

# Encode categorical variables
df['Orbit'] = df['Orbit'].astype('category').cat.codes
df['LaunchSite'] = df['LaunchSite'].astype('category').cat.codes
df['BoosterVersion'] = df['BoosterVersion'].astype('category').cat.codes

print("\nCleaned dataset shape:", df.shape)
print("Landing success rate:", df['Class'].mean())

df.to_csv("spacex_launch_dash.csv", index=False)
print("Cleaned data saved to spacex_launch_dash.csv")
