"""
EDA with Data Visualization
GitHub: https://github.com/yourusername/spacex-capstone
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("spacex_launch_dash.csv")

# 1. Scatter plot: Flight Number vs Payload Mass
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='FlightNumber', y='PayloadMass', hue='Class', palette={0:'red', 1:'green'})
plt.title('Flight Number vs Payload Mass (colored by Landing Success)')
plt.xlabel('Flight Number')
plt.ylabel('Payload Mass (kg)')
plt.legend(title='Landing Success', labels=['Failure', 'Success'])
plt.savefig("eda_flight_payload.png")
plt.show()

# 2. Bar chart: Success rate by orbit
orbit_success = df.groupby('Orbit')['Class'].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 6))
orbit_success.plot(kind='bar', color='steelblue')
plt.title('Landing Success Rate by Orbit Type')
plt.xlabel('Orbit')
plt.ylabel('Success Rate')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("eda_orbit_success.png")
plt.show()

# 3. Yearly trends
df['Year'] = pd.to_datetime(df['Date']).dt.year
yearly = df.groupby('Year')['Class'].mean()
plt.figure(figsize=(10, 6))
yearly.plot(kind='line', marker='o', color='green', linewidth=2)
plt.title('Yearly Landing Success Trend (2010–2024)')
plt.xlabel('Year')
plt.ylabel('Success Rate')
plt.ylim(0, 1.1)
plt.grid(True)
plt.savefig("eda_yearly_trend.png")
plt.show()

print("EDA visualizations saved!")
