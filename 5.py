l1 = [1, 2, 3, 4, 5]
s = 0

for i in range(len(l1)):
    s += l1[i]
a = s / len(l1)
print(f"Sum: {s}, Average: {a}")

s = sum(l1)
a = s / len(l1)
print(f"Sum using built-in function: {s}, Average using built-in function: {a}")
