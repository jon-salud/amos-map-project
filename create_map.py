import matplotlib.pyplot as plt
import pandas as pd
import io
import contextily as cx
import matplotlib.patheffects as patheffects

# Data for the nations, including approximate latitude and longitude
data = """
Nation,Latitude,Longitude
"Damascus (Aram)",33.5138,36.2765
"Gaza (Philistia)",31.5,34.4667
"Tyre (Phoenicia)",33.2733,35.1939
"Edom",30.3283,35.4392
"Ammon",31.9539,35.9106
"Moab",31.4816,35.7018
"Judah",31.7683,35.2137
"Israel (Northern Kingdom)",32.2284,35.2584
"""

map_df = pd.read_csv(io.StringIO(data))

# Create an annotated map overlaying fulfillment notes for each nation
fig, ax = plt.subplots(figsize=(10, 10))

# Add Basemap - CHANGED SOURCE HERE
ax.set_xlim([34, 37])
ax.set_ylim([30, 34])
# options are:
# cx.providers.OpenStreetMap.Mapnik (this is the default)
# cx.providers.Stamen.Terrain (this shows topography)
# cx.providers.Stamen.TonerLite (this is a clean black-and-white map)
# cx.providers.CartoDB.Positron (this is a clean light map)
# cx.providers.CartoDB.DarkMatter (this is a clean dark map)
# cx.providers.Esri.NatGeoWorldMap (this is a colorful map with some topography)
# cx.providers.Esri.WorldImagery (this is the mountainous satellite view)
cx.add_basemap(ax, crs="EPSG:4326", source=cx.providers.CartoDB.Positron, zoom=8) 
# You could also try cx.providers.Stamen.Terrain for a different look with topography

# # Add Dead Sea & Sea of Galilee for orientation (adjust transparency if needed against basemap)
# dead_sea = plt.Rectangle((35.4, 31.0), 0.2, 0.5, color="lightblue", alpha=0.6) # Increased alpha for better visibility on this map type
# sea_of_galilee = plt.Rectangle((35.5, 32.7), 0.15, 0.3, color="lightblue", alpha=0.6) # Increased alpha
# ax.add_patch(dead_sea)
# ax.add_patch(sea_of_galilee)

# Plot and annotate each nation with fulfillment notes
fulfillment_notes = {
    "Damascus (Aram)": "732 BC\nAssyria (2 Kgs 16:9)",
    "Gaza (Philistia)": "8th–6th c. BC\nAssyria/Babylon (Jer 47)",
    "Tyre (Phoenicia)": "586 BC Nebuchadnezzar\n332 BC Alexander",
    "Edom": "6th c. BC\nBabylon (Jer 49, Obadiah)",
    "Ammon": "582 BC\nBabylon (Jer 49)",
    "Moab": "582 BC\nBabylon (Jer 48)",
    "Judah": "586 BC\nBabylon destroys Jerusalem",
    "Israel (Northern Kingdom)": "722 BC\nAssyria (2 Kgs 17)"
}

for idx, row in map_df.iterrows():
    ax.scatter(row["Longitude"], row["Latitude"], color="red", s=120, edgecolors="black", zorder=5)
    # Changed text color to black for better contrast on lighter map
    ax.text(row["Longitude"]+0.05, row["Latitude"]+0.05, row["Nation"], fontsize=9, va="bottom", weight="bold", color='black',
            path_effects=[patheffects.withStroke(linewidth=3, foreground='white')]) # Inverted outline for readability
    
    note = fulfillment_notes.get(row["Nation"], "N/A")
    # Changed text color to dark blue for better contrast on lighter map
    ax.text(row["Longitude"]+0.05, row["Latitude"]-0.05, note,
            fontsize=8, va="top", color="darkblue",
            path_effects=[patheffects.withStroke(linewidth=3, foreground='white')]) # Inverted outline

# Add Tekoa (Amos's Home)
tekoa_lat = 31.62
tekoa_lon = 35.13
ax.scatter(tekoa_lon, tekoa_lat, color="purple", s=200, marker='*', edgecolors="white", zorder=6) # Star marker for emphasis
# Changed text color for Tekoa label for better contrast
ax.text(tekoa_lon + 0.05, tekoa_lat + 0.05, " ", fontsize=10, va="bottom", weight="bold", color='darkgreen', # Changed color
        path_effects=[patheffects.withStroke(linewidth=3, foreground='white')]) # Changed outline


# Title and styling
plt.title("Map of Amos 1–2: Nations, Judgments & Fulfillments", fontsize=14, weight="bold", color='black',
          bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', boxstyle='round,pad=0.5')) # Slightly higher alpha for title box
ax.set_xlabel("Longitude (approximate)", color='black',
              bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', boxstyle='round,pad=0.2'))
ax.set_ylabel("Latitude (approximate)", color='black',
              bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', boxstyle='round,pad=0.2'))


# Save the figure to a file
plt.savefig("amos_map_clean-light.png", bbox_inches='tight', dpi=300) # New filename
plt.show()