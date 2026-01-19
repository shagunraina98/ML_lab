l1 = [1,2,3,4,5]
l2 = [6,7,8,9,10]
print(l1+l2)
add = []
for i in range(len(l1)):
    add.append(l1[i] + l2[i])
print(f"Element-wise addition: {add}")