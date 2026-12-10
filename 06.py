# NOTE THIS IS NOT A VERY CLEAN SOLUTION (I ACTUALLY HAD TO GUESS THE ANSWER FOR PART 2)
# Day 6 
# assume 45 x 45 grid. # max is 2026
from collections import deque
def day6(content, p1):
    if p1:
        n = {}
        for line in content:
            a, b = line.split('-')
            c = b.split(',')
            if int(a) not in n:
                n[int(a)] = c
            else:
                n[int(a)].extend(c)
            for item in c:
                if int(item) not in n:
                    n[int(item)] = [a]
                else:
                    n[int(item)].append(a)
        for _ in range(20):
            to_remove = [i for i in n if len(n[i]) < 4]
            for i in to_remove:
                n.pop(i)
                for j in n:
                    if str(i) in n[j]:
                        n[j].remove(str(i))
            if len(n) == 1:
                return list(n.keys())[0]
    n = {}
    g = {}
    COORD_1 = (47, 30)
    COORD_2 = (29, 59)
    COORD_3 = (56, 35)
    TARGET = 2026
    for line in content:
        a, b = line.split('-')
        c = b.split(',')
        if int(a) not in n:
            n[int(a)] = c
        else:
            n[int(a)].extend(c)
        for item in c:
            if int(item) not in n:
                n[int(item)] = [a]
            else:
                n[int(item)].append(a)
    
    visited = {1} 
    queue = deque([(1, 0)]) 

    while queue:
        node, steps = queue.popleft()

        for neighbor in n[node]:
            if int(neighbor) not in visited:
                visited.add(int(neighbor))
                queue.append((int(neighbor), steps + 1))
            if int(neighbor) == TARGET:
                print('1', int(neighbor), steps+1)
                d1 = steps+1
                queue = []
                break
    
    visited = {2} 
    queue = deque([(2, 0)]) 

    while queue:
        node, steps = queue.popleft()

        for neighbor in n[node]:
            if int(neighbor) not in visited:
                visited.add(int(neighbor))
                queue.append((int(neighbor), steps + 1))
            if int(neighbor) == TARGET:
                print('2', int(neighbor), steps+1)
                d2 = steps+1
                queue = []
                break
    
    visited = {3} 
    queue = deque([(3, 0)]) 

    while queue:
        node, steps = queue.popleft()

        for neighbor in n[node]:
            if int(neighbor) == TARGET:
                print('3', int(neighbor), steps+1)
                d3 = steps+1
                queue = []
                break
            if int(neighbor) not in visited:
                visited.add(int(neighbor))
                queue.append((int(neighbor), steps + 1))
    x1, y1 = COORD_1
    x2, y2 = COORD_2
    x3, y3 = COORD_3

    for x in range(0, 200):
        for y in range(0, 200):
            if abs(x - x1) + abs(y - y1) == d1 and abs(x - x2) + abs(y - y2) == d2 and abs(x - x3) + abs(y - y3) == d3:
                print(f"{x},{y}")

content = open('6.txt').read().splitlines()
print("Part 1:", day6(content, True))
print("Part 2:", day6(content, False)) # answer is 33,51 (for me)
# NOTE THIS IS NOT A VERY CLEAN SOLUTION (I ACTUALLY HAD TO GUESS THE ANSWER FOR PART 2)
