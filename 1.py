import numpy as np

data = [12, 15, 18, 22, 25, 28, 30, 35, 40, 45]
print(f"Data: {data}")

# Using NumPy functions
mean = np.mean(data)
median = np.median(data)
std_dev = np.std(data)

print(f"Mean: {mean}")
print(f"Median: {median}")
print(f"Standard Deviation: {std_dev:.4f}")