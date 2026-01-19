a = [1, 2, 3, 4, 5]
k = 6

ans = {}

for i in range(len(a)):
    diff = k - a[i]
    if diff in a[i+1:]:
        ans[i] = a[i], diff
print(ans)