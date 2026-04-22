# ECG Signal Analysis and Heart Rate Detection in Python

This project demonstrates a basic biomedical signal processing workflow using Python. A public ECG record from the MIT-BIH Arrhythmia Database is loaded, filtered, analyzed for R-peak detection and used to estimate heart rate.

## Overview

Main tasks:
- Load ECG data from a public dataset
- Apply bandpass filtering
- Detect R-peaks
- Estimate heart rate
- Calculate RR intervals
- Compute basic HRV metrics (Mean RR, SDNN, RMSSD)
- Generate signal-processing plots

## Project Structure

```text
ecg-signal-analysis-python/
├── README.md
├── requirements.txt
├── src/
│   └── ecg_analysis.py
└── results/
    ├── raw_vs_filtered_ecg.png
    ├── r_peak_detection.png
    ├── heart_rate_trend.png
    └── rr_intervals.png

```
## Python File
`ecg_analysis.py`
Loads ECG data, filters the signal, detects R-peaks, estimates heart rate and saves output plots.


## Example Outputs

- Detected peaks: 13
- Average Heart Rate: 75.01 BPM
- Mean RR Interval: 0.8062 s
- SDNN: 0.0725 s
- RMSSD: 0.1241 s


![Raw vs Filtered ECG](results/raw_vs_filtered_ecg.png)

![R-Peak Detection](results/r_peak_detection.png)

![Heart Rate Trend](results/heart_rate_trend.png)

![RR INTERVALS](results/rr_intervals.png)

## Methods Used
1. Data Loading

ECG data is loaded from the MIT-BIH Arrhythmia Database using the wfdb package.

2. Filtering

A Butterworth bandpass filter is used to reduce noise and emphasize QRS complexes.

3. Peak Detection

R-peaks are detected using scipy.signal.find_peaks.

4. Heart Rate Estimation

Heart rate is calculated from RR intervals and expressed in beats per minute (BPM).

5. HRV Metrics

RR intervals were used to compute: Mean RR interval, SDNN and RMSSD

## How to Run
1. Create and activate a virtual environment
2. Install dependencies:
python3 -m pip install -r requirements.txt
3. Run the script:
python3 src/ecg_analysis.py

## Skills Demonstrated
- Python
- Biomedical signal processing
- ECG analysis
- Filtering and peak detection
- Heart rate estimation
- RR interval analysis
- Basic HRV feature extraction
- Time-series visualization


## Notes
This project uses a public ECG dataset from the MIT-BIH Arrhythmia Database for demonstration purposes.

HRV metrics shown here are illustrative because they were computed from a short 10-sec ECG segment.

Potential applications include wearable monitoring, stress analysis, fitness tracking and cardiovascular research.
