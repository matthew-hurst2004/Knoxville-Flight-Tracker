from opensky_api import OpenSkyApi
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import time

# Bounding box
min_lat = 35.7
max_lat = 36.10
min_lon = -84.36
max_lon = -83.55

api = OpenSkyApi()

def get_aircraft():
    states = api.get_states(bbox=(min_lat, max_lat, min_lon, max_lon))
    aircraft_list = []

    if not states or not states.states:
        return aircraft_list

    for ac in states.states:
        if ac.latitude and ac.longitude:
            callsign = ac.callsign.strip() if ac.callsign else "Unknown"
            aircraft_list.append((ac.latitude, ac.longitude, callsign))
    return aircraft_list

def plot_aircraft(aircraft_list):
    plt.clf()  # Clear previous plot

    ax = plt.axes(projection=ccrs.PlateCarree())
    ax.set_extent([min_lon, max_lon, min_lat, max_lat], crs=ccrs.PlateCarree())
    ax.coastlines(resolution='10m')
    gl = ax.gridlines(draw_labels=True)

    gl.top_labels = False   # remove top labels
    gl.right_labels = False # remove right labels
    gl.left_labels = True   # left labels
    gl.bottom_labels = True # bottom labels

    # Plot each aircraft
    for lat, lon, callsign in aircraft_list:
        ax.plot(lon, lat, 'ro', markersize=6)  # red dot
        ax.text(lon + 0.01, lat + 0.01, callsign, fontsize=8)

    plt.title("Aircraft in Greater Knoxville Area", pad=20)
    plt.pause(0.1)  # Allows the plot to update

def main():
    fig = plt.figure(figsize=(8, 8))

    while True:
        aircraft_list = get_aircraft()
        if aircraft_list:
            plot_aircraft(aircraft_list)
            print(f"{len(aircraft_list)} aircraft plotted.")
        else:
            print("No aircraft in bounding box.")
        time.sleep(15)

if __name__ == "__main__":
    main()

