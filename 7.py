l1 = [1,2,3,4,5]

min1 = l1[0]
max1 = l1[0]
for i in range(len(l1)):
    if l1[i] < min1:
        min1 = l1[i]
    if l1[i] > max1:
        max1 = l1[i]
        max1 = l1[i]
print(f"Min: {min1}, Max: {max1}")

min1 = min(l1)
max1 = max(l1)
print(f"Min using built-in function: {min1}, Max using built-in function: {max1}")