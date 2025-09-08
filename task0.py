n = [int(a) for a in input().split()]
b = []
for i in range(len(n) - 1):
    if n[i] < n[i + 1]:
        b.append(n[i + 1])
print(b)
