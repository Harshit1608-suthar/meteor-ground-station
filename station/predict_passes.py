from skyfield.api import load, wgs84

satellites = load.tle_file(
    'https://celestrak.org/NORAD/elements/gp.php?GROUP=weather&FORMAT=tle',
    reload=True
)
meteor_sats = [sat for sat in satellites if 'METEOR-M2' in sat.name]

observer = wgs84.latlon(30.73, 76.78, elevation_m=321)

ts = load.timescale()
t0 = ts.now()
t1 = t0 + 1

frequencies = {
    'METEOR-M2 3': '137.900 MHz',
    'METEOR-M2 4': '137.900 MHz',
}

for sat in meteor_sats:
    t, events = sat.find_events(observer, t0, t1, altitude_degrees=10.0)
    print(f"\n--- {sat.name} ({frequencies.get(sat.name, 'unknown freq')}) ---")

    aos_time = None
    for ti, event in zip(t, events):
        if event == 0:
            aos_time = ti
        elif event == 1:
            topocentric = (sat - observer).at(ti)
            alt, az, distance = topocentric.altaz()
            max_elev = alt.degrees
        elif event == 2:
            los_time = ti
            if aos_time is not None and max_elev >= 25:
                print(f"AOS: {aos_time.utc_strftime('%Y-%m-%d %H:%M:%S')}  "
                      f"Max Elev: {max_elev:.1f}°  "
                      f"LOS: {los_time.utc_strftime('%Y-%m-%d %H:%M:%S')}")