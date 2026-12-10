# Day 4 [O(n) solution]
def day4(content, p1):
    if p1:
        count = 0
        for line in content:
            vv = True
            for l in range(1, len(line)+1):
                v = True
                for offset in range(l):
                    chars = set(line[offset::l]) - {'?'}
                    if len(chars) > 1:
                        v = False
                        break
                if v == True:
                    count += l
                    vv = False
                    break
            if vv == True:
                count += len(chars) 
        return count
    count = 0
    dontent = ''.join(content)
    vv = True
    for l in range(1, len(dontent)+1):
        v = True
        for offset in range(l):
            chars = set(dontent[offset::l]) - {'?'}
            if len(chars) > 1:
                v = False
                break
        if v == True:
            return l
    if vv == True:
        return len(chars)

content = open('4.txt').read().splitlines()
print("Part 1:", day4(content, True))
print("Part 2:", day4(content, False))
