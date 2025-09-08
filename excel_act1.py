import numpy as np
import statistics as stats

glucose_data = [
    95, 90, 105, 108, 105, 110, 128, 124, 108, 100,
    118, 130, 120, 108, 99, 97, 106, 101, 130, 130,
    91, 114, 124, 130, 112, 100, 125, 119, 126, 103,
    122, 128, 124, 113, 124, 104, 94, 124, 120, 109,
    126, 91, 123, 115, 111, 119, 97, 116, 106, 94,
    108, 111, 104, 125, 95, 116, 99, 129, 123, 92,
    126, 99, 129, 94, 118, 115, 111, 118, 125, 102,
    97, 128, 94, 123, 126, 106, 96, 101, 124, 122,
    100, 119, 100, 103, 110, 99, 106, 119, 93, 111,
    109, 122, 118, 124, 115, 97, 110, 100, 129, 92
]


mean_val = np.mean(glucose_data)
median_val = np.median(glucose_data)
mode_val = stats.multimode(glucose_data)
range_val = np.max(glucose_data) - np.min(glucose_data)
variance_sample = np.var(glucose_data, ddof=1)
std_dev_sample = np.std(glucose_data, ddof=1)
mean_deviation = stats.mean(np.abs(glucose_data - mean_val))

print(f"Mean: {mean_val:.2f}")
print(f"Median: {median_val:.2f}")
print(f"Mode: {mode_val}")
print(f"Range: {range_val}")
print(f"Mean Deviation: {mean_deviation:.2f}")
print(f"Sample Variance: {variance_sample:.2f}")
print(f"Sample Standard Deviation: {std_dev_sample:.2f}")