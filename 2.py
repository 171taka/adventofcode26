# Day 2 [O(n) solution]
def day2(content, p1):
    if p1:
        message = "roygbv" * len(content) * len(content)
        i = 1
        for letter in content:
            while True:
                if message[i] == letter:
                    i += 1
                    break
                else: 
                    i += 1
        return i-1
    message = "roygbv" * len(content) * len(content)
    priority = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}
    content_sort = sorted(content, key=lambda x: priority.get(x))
    i = 1
    for letter in content_sort:
        while True:
            if message[i] == letter:
                i += 1
                break
            else: 
                i += 1
    return i-1

content = open('2.txt').read()
print("Part 1:", day2(content, True))
print("Part 2:", day2(content, False))
#print(6*len(content) - 5) # dynamic programming solution lol [O(1) solution]
