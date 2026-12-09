# Day 3 [O(n^2) solution]
def day3(content, p1):
    if p1:
        dontent = []
        count = 0
        for i in range(len(content)):
            dontent.append([x for x in content[i]])
        locs = []
        for i in range(len(dontent)):
            for j in range(len(dontent[i])):
                if dontent[i][j] == '#':
                    locs.append((i, j))
        for i in range(len(locs)):
            for j in range(i+1, len(locs), 1):
                if locs[i][0] == locs[j][0] and (locs[i][0] + (locs[j][1] - locs[i][1]), locs[i][1]) in locs and (locs[i][0] + (locs[j][1] - locs[i][1]), locs[j][1]) in locs:
                    count += 1
        return count
    dontent = []
    count = 0
    for i in range(len(content)):
        dontent.append([x for x in content[i]])
    locs = []
    counted = []
    for i in range(len(dontent)):
        for j in range(len(dontent[i])):
            if dontent[i][j] == '#':
                locs.append((i, j))
    for i in range(len(locs)):
        for j in range(i+1, len(locs), 1):
            if (locs[i][0] + (locs[i][1] - locs[j][1]), locs[i][1] + (locs[j][0] - locs[i][0])) in locs and (locs[j][0] + (locs[i][1] - locs[j][1]), locs[j][1] + (locs[j][0] - locs[i][0])) in locs and not sorted([(locs[i][0] + (locs[i][1] - locs[j][1]), locs[i][1] + (locs[j][0] - locs[i][0])), (locs[j][0] + (locs[i][1] - locs[j][1]), locs[j][1] + (locs[j][0] - locs[i][0])), locs[i], locs[j]]) in counted:
                count += 1
                counted.append(sorted([(locs[i][0] + (locs[i][1] - locs[j][1]), locs[i][1] + (locs[j][0] - locs[i][0])), (locs[j][0] + (locs[i][1] - locs[j][1]), locs[j][1] + (locs[j][0] - locs[i][0])), locs[i], locs[j]]))
    return count

content = open('3.txt').read().splitlines()
print("Part 1:", day3(content, True))
print("Part 2:", day3(content, False))
