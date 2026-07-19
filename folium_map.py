"""
Interactive Folium Map for Launch Sites
GitHub: https://github.com/yourusername/spacex-capstone
"""
import folium
import pandas as pd
from folium.plugins import MarkerCluster

df = pd.read_csv("spacex_launch_geo.csv")

# Create base map centered on Florida
site_map = folium.Map(location=[28.5, -80.6], zoom_start=5)

# Add marker cluster
marker_cluster = MarkerCluster().add_to(site_map)

# Add markers for each launch
for idx, row in df.iterrows():
    color = 'green' if row['Class'] == 1 else 'red'
    folium.Marker(
        location=[row['Latitude'], row['Longitude']],
        popup=f"Launch: {row['Date']}<br>Payload: {row['PayloadMass']} kg<br>Outcome: {'Success' if row['Class']==1 else 'Failure'}",
        icon=folium.Icon(color=color, icon='rocket', prefix='fa')
    ).add_to(marker_cluster)

# Add launch site circles
launch_sites = df[['LaunchSite', 'Latitude', 'Longitude']].drop_duplicates()
for idx, row in launch_sites.iterrows():
    folium.Circle(
        location=[row['Latitude'], row['Longitude']],
        radius=1000,
        color='blue',
        fill=True,
        popup=row['LaunchSite']
    ).add_to(site_map)

# Proximity analysis - add coastline and city markers
coastline = folium.Marker([28.563, -80.568], popup="Coastline", icon=folium.Icon(color='blue'))
coastline.add_to(site_map)

site_map.save("launch_site_map.html")
print("Map saved to launch_site_map.html")
