import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt, find_peaks
import wfdb

# Create results folder
os.makedirs("results", exist_ok=True)

# Load ECG record no. 100 from MIT-BIH database
record = wfdb.rdrecord("100", pn_dir="mitdb")

# First ECG channel
signal = record.p_signal[:, 0]
fs = record.fs

# Use first 10 seconds
duration_sec = 10
n_samples = int(fs * duration_sec)

ecg = signal[:n_samples]
time = np.arange(n_samples) / fs

# Bandpass filter
def bandpass_filter(data, lowcut, highcut, fs, order=2):
    nyquist = 0.5 * fs
    low = lowcut / nyquist
    high = highcut / nyquist
    b, a = butter(order, [low, high], btype='band') 
    return filtfilt(b, a, data)
# Apply BP filter to isolate QRS complex
filtered_ecg = bandpass_filter(ecg, 5, 15, fs)

# Detect R peaks
peaks, _ = find_peaks(
    filtered_ecg,
    distance=fs * 0.6,
    height=np.mean(filtered_ecg)
)

# Heart rate
rr_intervals = np.diff(peaks) / fs
heart_rate = 60 / rr_intervals

# HRV Metrics
mean_rr = np.mean(rr_intervals)#mean
sdnn = np.std(rr_intervals) #standard deviation
rr_diff = np.diff(rr_intervals) #difference between successive RR intervals
rmsdd = np.sqrt(np.mean(rr_diff ** 2)) #root mean square of successive differences

# Plot raw vs filtered ECG
plt.figure(figsize=(10,4))
plt.plot(time, ecg, label="Raw ECG")
plt.plot(time, filtered_ecg, label="Filtered ECG")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Raw vs Filtered ECG")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("results/raw_vs_filtered_ecg.png", dpi=300)
plt.close()

# Plot R peak detection
plt.figure(figsize=(10,4))
plt.plot(time, filtered_ecg, label="Filtered ECG")
plt.plot(peaks/fs, filtered_ecg[peaks], "ro", label="R Peaks")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("R Peak Detection")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("results/r_peak_detection.png", dpi=300)
plt.close()

# Plot heart rate trend
plt.figure(figsize=(8,4))
plt.plot(range(1, len(heart_rate)+1), heart_rate, marker="o")
plt.xlabel("Beat Interval")
plt.ylabel("Heart Rate (BPM)")
plt.title("Estimated Heart Rate Trend")
plt.grid(True)
plt.tight_layout()
plt.savefig("results/heart_rate_trend.png", dpi=300)
plt.close()

#plot RR intervals
plt.figure(figsize=(8,4))
plt.plot(range(1, len(rr_intervals)+1), rr_intervals, marker="o")
plt.xlabel("RR Interval Index")
plt.ylabel("RR Interval (s)")
plt.title("RR Intervals across beats")
plt.grid(True)
plt.tight_layout()
plt.savefig("results/rr_intervals.png", dpi=300)
plt.close()

print("ECG analysis completed.")
print("Detected peaks:", len(peaks))
print("Average Heart Rate:", round(np.mean(heart_rate), 2), "BPM")

print("Mean RR Interval:", round(mean_rr,4), "s")
print("SDNN:", round(sdnn, 4), "s")
print("RMSSD:", round(rmsdd, 4), "s")
