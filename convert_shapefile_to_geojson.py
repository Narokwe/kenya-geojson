import geopandas as gpd
import os

# Path to your shapefile folder (pick the .shp file inside the folder)
shapefile_path = "/home/augustine-narokwe/Downloads/gadm41_KEN_shp (3)/gadm41_KEN_1.shp"  # Level 1 = counties

# Read the shapefile
gdf = gpd.read_file(shapefile_path)

# Inspect columns to find the county names
print("Columns in shapefile:", gdf.columns)
print(gdf.head())

# Rename the column with county names to "County" if needed
# For GADM Level 1, usually the column is 'NAME_1'
if 'NAME_1' in gdf.columns:
    gdf = gdf.rename(columns={'NAME_1': 'County'})

# Optional: check CRS and convert to WGS84 if needed
if gdf.crs.to_string() != 'EPSG:4326':
    gdf = gdf.to_crs(epsg=4326)

# Save as GeoJSON
geojson_path = "/home/augustine-narokwe/Downloads/kenyan_counties.geojson"
gdf.to_file(geojson_path, driver="GeoJSON")

print(f"GeoJSON saved at: {geojson_path}")