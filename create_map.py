import matplotlib.pyplot as plt
import pandas as pd
import io
import contextily as cx
import matplotlib.patheffects as patheffects # 1. ADD THIS LINE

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

# Add Basemap
ax.set_xlim([34, 37])
ax.set_ylim([30, 34])
cx.add_basemap(ax, crs="EPSG:4326", source=cx.providers.Esri.WorldImagery, zoom=8)

# Add Dead Sea & Sea of Galilee for orientation
dead_sea = plt.Rectangle((35.4, 31.0), 0.2, 0.5, color="lightblue", alpha=0.4)
sea_of_galilee = plt.Rectangle((35.5, 32.7), 0.15, 0.3, color="lightblue", alpha=0.4)
ax.add_patch(dead_sea)
ax.add_patch(sea_of_galilee)

# Plot and annotate each nation with fulfillment notes
fulfillment_notes = {
    "Damascus (Aram)": "732 BC – Assyria (2 Kgs 16:9)",
    "Gaza (Philistia)": "8th–6th c. BC – Assyria/Babylon (Jer 47)",
    "Tyre (Phoenicia)": "586 BC Nebuchadnezzar / 332 BC Alexander",
    "Edom": "6th c. BC – Babylon (Jer 49, Obadiah)",
    "Ammon": "582 BC – Babylon (Jer 49)",
    "Moab": "582 BC – Babylon (Jer 48)",
    "Judah": "586 BC – Babylon destroys Jerusalem",
    "Israel (Northern Kingdom)": "722 BC – Assyria (2 Kgs 17)"
}

for idx, row in map_df.iterrows():
    ax.scatter(row["Longitude"], row["Latitude"], color="red", s=120, edgecolors="black", zorder=5)
    ax.text(row["Longitude"]+0.05, row["Latitude"]+0.05, row["Nation"], fontsize=9, va="bottom", weight="bold", color='white',
            # 2. THIS LINE IS NOW FIXED
            path_effects=[patheffects.withStroke(linewidth=3, foreground='black')])
    
    note = fulfillment_notes.get(row["Nation"], "N/A")
    ax.text(row["Longitude"]+0.05, row["Latitude"]-0.05, note,
            fontsize=8, va="top", color="yellow",
            # 3. THIS LINE IS ALSO FIXED
            path_effects=[patheffects.withStroke(linewidth=3, foreground='black')])

# Title and styling
plt.title("Map of Amos 1–2: Nations, Judgments & Fulfillments", fontsize=14, weight="bold", color='black',
          bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', boxstyle='round,pad=0.5'))
ax.set_xlabel("Longitude (approximate)", color='black',
              bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', boxstyle='round,pad=0.2'))
ax.set_ylabel("Latitude (approximate)", color='black',
              bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', boxstyle='round,pad=0.2'))


# Save the figure to a file
plt.savefig("amos_map_with_basemap.png", bbox_inches='tight', dpi=300)
plt.show()