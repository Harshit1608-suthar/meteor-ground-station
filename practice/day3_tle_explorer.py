# from skyfield.api import EarthSatellite

# # These two lines + name would normally come from a downloaded file
# line1 = "1 33591U 09005A   26212.54791667  .00000098  00000-0  67512-4 0  9997"
# line2 = "2 33591  99.1963 123.4567 0013456  87.6543 272.6789 14.12345678123456"
# name = "NOAA 19"

# satellite = EarthSatellite(line1, line2, name)
# print(satellite)
# print("Epoch:", satellite.epoch.utc_jpl())




# from skyfield.api import load

# satellites = load.tle_file('Meteor_tles.txt')  # same file as before
# print(f"Loaded {len(satellites)} total satellites from file")

# meteor_sats = [sat for sat in satellites if 'METEOR-M2' in sat.name]

# for sat in meteor_sats:
#     print(sat.name, sat.model.satnum)




# from skyfield.api import wgs84

# observer = wgs84.latlon(30.73, 76.78, elevation_m=321)
# print( observer)




from skyfield.api import load, wgs84

# --- Steps 1 & 2: Load TLE data, filter to Meteor satellites ---
satellites = load.tle_file('Meteor_tles.txt')
meteor_sats = [sat for sat in satellites if 'METEOR-M2' in sat.name]

# --- Step 3: Define your observer (Chandigarh ground station) ---
observer = wgs84.latlon(30.73, 76.78, elevation_m=321)

# --- Step 4: Find pass events for each satellite, next 24 hours ---
ts = load.timescale()
t0 = ts.now()
t1 = t0 + 1

# --- Step 5: frequency lookup, since find_events() knows nothing about radio ---
frequencies = {
    'METEOR-M2 3': '137.900 MHz',
    'METEOR-M2 4': '137.900 MHz',
}

for sat in meteor_sats:
    t, events = sat.find_events(observer, t0, t1, altitude_degrees=10.0)
    print(f"\n--- {sat.name} ({frequencies.get(sat.name, 'unknown freq')}) ---")

    aos_time = None
    for ti, event in zip(t, events):
        if event == 0:  # AOS
            aos_time = ti
        elif event == 1:  # Culmination — compute elevation here
            topocentric = (sat - observer).at(ti)
            alt, az, distance = topocentric.altaz()
            max_elev = alt.degrees
        elif event == 2:
            los_time = ti
            if aos_time is not None:  # skip incomplete passes
                print(f"AOS: {aos_time.utc_strftime('%Y-%m-%d %H:%M:%S')}  "
                f"Max Elev: {max_elev:.1f}°  "
                f"LOS: {los_time.utc_strftime('%Y-%m-%d %H:%M:%S')}")