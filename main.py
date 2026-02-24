import requests
import json
import datetime
import pandas as pd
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
filtered_df['Time'] = pd.to_datetime(filtered_df['time'], unit='ms')
filtered_df = filtered_df.dropna(subset=['Depth'])
print(filtered_df)

