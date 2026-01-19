import numpy as np

arr = np.array([1, 2, 3, 4, 5])
sum = 0

for i in range(len(arr)):
    sum += arr[i]   
    print(f" Sum at index {i}: {sum}")