import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

rate, data = wavfile.read(r"C:\Users\Ni\Downloads\noise_48000hz.wav")
print(rate)
print(data.shape)
print(data.dtype)

five_sec = data[:rate * 5]

fft_res = np.fft.fft(five_sec)
freq=np.fft.fftfreq(len(five_sec),1/rate)
plt.plot(freq[:len(freq)//2], np.abs(fft_res)[:len(freq)//2])
plt.xlabel("Frequency (Hz)")    
plt.ylabel("Magnitude")
plt.title("Frequency Spectrum")
plt.grid()
plt.show()