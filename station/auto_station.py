from station.predict_passes import predict_passes
from station.capture_pass import capture_pass

if __name__ == '__main__':
    location = {'lat': 40.0, 'lon': -105.0}
    passes = predict_passes('data/tle/noaa.tle', location)
    if passes:
        capture_pass()
    else:
        print('No passes predicted at this time.')
