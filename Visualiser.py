# Inbuilt
import json

# Third Party
import folium

# Local
from api_key import *

with open("data.json", "r") as finnish_embassy_information:
    chronological_order = sorted(
        [
            (city_data["Close_Date"], city_data)
            for country_data in json.load(finnish_embassy_information).values()
            for city_data in country_data
        ],
        key = lambda x:x[0]
    )

folium_map = folium.Map(
    location=chronological_order[0][1]["coordinates"], 
    zoom_start=12, 
    tiles="https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png?" + "key={}".format(api_key),
    attr="basemaps.cartocdn.com",
    max_bounds=True,
    min_lat=-90,
    max_lat=90,
    min_lon=-180,
    max_lon=180,
    min_zoom=3,
)

for date_closed, city_data in chronological_order:
    folium.Marker(
        location=city_data["coordinates"],
        tooltip="Finnish Embassy in {} closed on {}".format(city_data["City"], date_closed),
    ).add_to(folium_map)

folium.PolyLine(
    [
        city_data["coordinates"]
        for closed_date, city_data 
        in chronological_order
    ], 
    tooltip="Order of Closures"
).add_to(folium_map)

folium_map.save("Finnish_Embassy_Closures_Map.html")