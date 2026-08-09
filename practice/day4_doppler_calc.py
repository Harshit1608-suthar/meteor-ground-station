import numpy as np

# Day 4: Doppler shift estimate for NOAA 137 MHz downlink
transmit_freq = 137.5e6
velocity_m_s = 7500  # approximate satellite speed
c = 299792458.0

# Line-of-sight speed depends on pass geometry; here we use a simple example.
os_velocity = 100.0
fd = transmit_freq * (os_velocity / c)
print(f'Doppler shift estimate: {fd:.2f} Hz')
