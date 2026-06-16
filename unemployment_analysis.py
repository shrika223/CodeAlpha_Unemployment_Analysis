import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Unemployment in India.csv")

# Clean dataset
df.columns = df.columns.str.strip()
df.dropna(inplace=True)

print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# =========================
# GRAPH 1
# Top 10 States by Average Unemployment Rate
# =========================

state_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

plt.figure(figsize=(12,6))
state_avg.sort_values(ascending=False).head(10).plot(kind='bar')
plt.title("Top 10 States with Highest Average Unemployment Rate")
plt.xlabel("State")
plt.ylabel("Unemployment Rate (%)")
plt.tight_layout()
plt.show()

# =========================
# GRAPH 2
# Unemployment Trend Over Time
# =========================

date_avg = df.groupby('Date')['Estimated Unemployment Rate (%)'].mean()

plt.figure(figsize=(12,6))
plt.plot(date_avg.index, date_avg.values)
plt.title("Average Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.tight_layout()
plt.show()

# =========================
# GRAPH 3
# Urban vs Rural Comparison
# =========================

area_avg = df.groupby('Area')['Estimated Unemployment Rate (%)'].mean()

plt.figure(figsize=(8,5))
area_avg.plot(kind='bar')
plt.title("Urban vs Rural Unemployment Rate")
plt.xlabel("Area")
plt.ylabel("Unemployment Rate (%)")
plt.tight_layout()
plt.show()

# =========================
# SUMMARY
# =========================

print("\nAverage Unemployment Rate by Area:")
print(area_avg)