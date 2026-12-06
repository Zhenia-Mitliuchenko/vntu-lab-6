words = input().split()
counts = {}
result = []

for word in words:
    result.append(str(counts.get(word, 0)))
    counts[word] = counts.get(word, 0) + 1

print(*result)