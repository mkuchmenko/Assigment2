import requests
import json
import datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pyexpat import features

data = requests.get("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson").json()

with open("earthquake.json","w",encoding="utf-8") as f:
    json.dump(data,f,indent=4)

table=[]
for i in (data["features"]):
    row={
    'place': i["properties"]["place"],
    "magnitude": i["properties"]["mag"],
    "time": i["properties"]["time"],
    "depth": i["geometry"]["coordinates"][2],
    }
    table.append(row)

df = pd.DataFrame(table)
filtered_df = df[df['magnitude'] > 3.0]
filtered_df['time'] = pd.to_datetime(filtered_df['time'], unit='ms')
filtered_df = filtered_df.dropna(subset=['depth'])
print(filtered_df)

avg_mn=np.mean(filtered_df['magnitude'])
print(avg_mn)
avg_md=np.median(filtered_df['magnitude'])
print(avg_md)
avg_max=np.max(filtered_df['magnitude'])
print(avg_max)

largest=filtered_df.nlargest(5,'magnitude')
message=largest[['place','time','magnitude']]
print(f"Top 5 biggest earthquakes: {message}")

corr=filtered_df['magnitude'].corr(filtered_df['depth'])
print(f"\nCorrelation: {corr}")

filtered_df['country']=filtered_df['place'].str.split(',').str[-1]
top_region = filtered_df['country'].value_counts().idxmax()
print(f"Most popular region: {top_region}")


plt.figure(figsize=(8, 5))
plt.hist(filtered_df['magnitude'], bins=50, color='pink', edgecolor='black')
plt.title('Розподіл магнітуд землетрусів')
plt.xlabel('Магнітуда')
plt.ylabel('Кількість випадків')
plt.grid(axis='y', alpha=0.3)
plt.show()

plt.figure(figsize=(10, 6))
plt.scatter(filtered_df['depth'], filtered_df['magnitude'], alpha=0.5, c='pink', edgecolors='black')
plt.title('Залежність магнітуди від глибини')
plt.xlabel('Глибина (км)')
plt.ylabel('Магнітуда')
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

top_5_regions = filtered_df['country'].value_counts().head(5)
plt.figure(figsize=(10, 6))
plt.bar(top_5_regions.index, top_5_regions.values, color='pink', edgecolor='black')
plt.title('Топ-5 країн за кількістю землетрусів')
plt.xlabel('Країна / Регіон')
plt.ylabel('Кількість подій')
plt.xticks(rotation=45) # Повертаємо назви, щоб вони не накладалися
plt.show()

print("Висновок: Найчастіше землетруси трапляються магнітуди 4.4-4.7\nНайпопулярніший регіон для землетрусів: Аляска")