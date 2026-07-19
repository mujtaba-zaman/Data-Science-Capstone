"""
SpaceX Web Scraping from Wikipedia
GitHub: https://github.com/yourusername/spacex-capstone
"""
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Wikipedia Falcon 9 launch history
url = "https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches"

response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# Find all tables with launch data
tables = soup.find_all('table', {'class': 'wikitable'})
print(f"Found {len(tables)} tables")

# Extract launch records from tables
launch_data = []
for table in tables:
    rows = table.find_all('tr')
    for row in rows[1:]:  # Skip header
        cells = row.find_all(['td', 'th'])
        if len(cells) >= 6:
            launch_data.append({
                'FlightNo': cells[0].get_text(strip=True),
                'Date': cells[1].get_text(strip=True),
                'Payload': cells[3].get_text(strip=True) if len(cells) > 3 else '',
                'Orbit': cells[4].get_text(strip=True) if len(cells) > 4 else '',
                'LaunchSite': cells[5].get_text(strip=True) if len(cells) > 5 else '',
                'Outcome': cells[-1].get_text(strip=True)
            })

df_scraped = pd.DataFrame(launch_data)
print(df_scraped.head())
df_scraped.to_csv("dataset_part_2.csv", index=False)
print("Scraped data saved to dataset_part_2.csv")
