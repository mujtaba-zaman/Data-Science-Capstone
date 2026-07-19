"""
EDA with SQL Queries
GitHub: https://github.com/yourusername/spacex-capstone
"""
import pandas as pd
import sqlite3

df = pd.read_csv("spacex_launch_dash.csv")

# Create SQLite in-memory database
conn = sqlite3.connect(":memory:")
df.to_sql("SPACEXTBL", conn, index=False)

# Query 1: Launch site names and locations
query1 = "SELECT DISTINCT LaunchSite FROM SPACEXTBL"
print("Launch Sites:")
print(pd.read_sql(query1, conn))

# Query 2: Total payload mass
query2 = "SELECT SUM(PayloadMass) AS TotalPayload FROM SPACEXTBL"
print("\nTotal Payload Mass:")
print(pd.read_sql(query2, conn))

# Query 3: Average payload mass by booster version
query3 = "SELECT BoosterVersion, AVG(PayloadMass) AS AvgPayload FROM SPACEXTBL GROUP BY BoosterVersion"
print("\nAverage Payload by Booster Version:")
print(pd.read_sql(query3, conn))

# Query 4: Success vs failure counts
query4 = "SELECT Class, COUNT(*) AS Count FROM SPACEXTBL GROUP BY Class"
print("\nSuccess vs Failure Counts:")
print(pd.read_sql(query4, conn))

# Query 5: Rank launch sites by success rate
query5 = """
SELECT LaunchSite, 
       AVG(Class) AS SuccessRate, 
       COUNT(*) AS TotalLaunches
FROM SPACEXTBL 
GROUP BY LaunchSite 
ORDER BY SuccessRate DESC
"""
print("\nLaunch Sites Ranked by Success Rate:")
print(pd.read_sql(query5, conn))

# Query 6: Time analysis - monthly success rate
df['Month'] = pd.to_datetime(df['Date']).dt.month
query6 = "SELECT Month, AVG(Class) AS SuccessRate FROM SPACEXTBL GROUP BY Month ORDER BY Month"
print("\nMonthly Success Rate:")
print(pd.read_sql(query6, conn))

conn.close()
