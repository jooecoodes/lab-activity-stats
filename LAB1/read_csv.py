import numpy as np
import pandas as pd
import statistics as stats

df = pd.read_csv("earthquakes_1000.csv")
mags = df["mag"].dropna().to_numpy()

mean_val = np.mean(mags)
median_val = np.median(mags)
mode_val = stats.multimode(mags.tolist())
range_val = np.max(mags) - np.min(mags)
variance_sample = np.var(mags, ddof=1)
std_dev_sample = np.std(mags, ddof=1)
mean_deviation = stats.mean(np.abs(mags - mean_val))

print(f"Mean: {mean_val:.2f}")
print(f"Median: {median_val:.2f}")
print(f"Mode: {mode_val}")
print(f"Range: {range_val:.2f}")
print(f"Mean Deviation: {mean_deviation:.2f}")
print(f"Sample Variance: {variance_sample:.2f}")
print(f"Sample Standard Deviation: {std_dev_sample:.2f}")
