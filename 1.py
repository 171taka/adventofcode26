# Day 1 [O(n) solution]
from collections import Counter

def day1(content, p1):
    if p1:
        counts = Counter(content)
        counts = sorted(counts, key=counts.get, reverse=True)
        t = 1
        item = []
        for i in range(len(counts)):
            if len(item) == 3:
                break
            if counts[i] not in item:
                item.append(counts[i])
                t *= int(counts[i])
        return t
    counts = Counter(content)
    counts = sorted(counts, key=counts.get, reverse=False)
    t = 1
    item = []
    for i in range(len(counts)):
        if len(item) == 3:
            break
        if counts[i] not in item:
            item.append(counts[i])
            t *= int(counts[i])
    return t
content = open('1.txt').read().splitlines()
print("Part 1:", day1(content, True))
print("Part 2:", day1(content, False))
