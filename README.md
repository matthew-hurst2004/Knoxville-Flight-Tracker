# Greater Knoxville Area Flight Tracker

This project was a simple and fun project to track all broadcasted air traffic in the greater Knoxville area in East Tennessee. The
area is hard-coded in the program.

The program updates the map every 15 seconds. The API is rate-limited, and 15 seconds seems to be a good time value to keep the map
updated while respecting the rate limit of the free API.

Must run:

pip install matplotlib

and

pip install cartopy

Data retrieved from the public API - The OpenSky Network, https://opensky-network.org
