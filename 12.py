# Day 12
from collections import deque
from heapq import heappush, heappop

def day12(content, p1):
    if p1:
        mundane = {}
        recursive = {}
        paths = {}
        dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        opp = [2, 3, 0, 1]
        # STEP 1: USE BFS TO FIND COSTS BETWEEN MODULES.
        for module in content:
            module = module.strip().split('\n\n')
            recursive[module[0][6]] = module[1].split('\n')
            mundane[module[0][6]] = module[2].split('\n')
            # Possible Paths is represented by (INITIAL, END) UP = 1, RIGHT = 2, DOWN = 3, LEFT = 4
            # Use BFS to find the possible paths.
            LENGTH = len(mundane[module[0][6]])
            doors = [(0, LENGTH//2), (LENGTH//2, LENGTH-1), (LENGTH-1, LENGTH//2), (LENGTH//2, 0)]
            possible = {}
            for c, f in enumerate(doors):
                visited = {f: 0}
                queue = deque([f])
                while queue:
                    fy, fx = queue.popleft()
                    if (fy, fx) in doors:
                        possible[(c, doors.index((fy, fx)))] = visited[(fy, fx)]
                    for dy, dx in dirs:
                        if fy+dy == LENGTH or fy+dy < 0 or fx+dx == LENGTH or fx+dx < 0:
                            continue
                        elif mundane[module[0][6]][fy+dy][fx+dx] == '.' and (fy+dy, fx+dx) not in visited:
                            visited[(fy+dy, fx+dx)] = visited[(fy, fx)] + 1
                            queue.append((fy+dy, fx+dx))
            paths[module[0][6]] = possible

        # STEP 2: USE DJIKSTRA'S ALGORITHM AND EXPAND THE RECURSION.
        for _ in range(9):
            next_paths = {}
            for module in recursive:
                LENGTH = len(recursive[module])
                doors = [(0, LENGTH//2, 0), (LENGTH//2, LENGTH-1, 1), (LENGTH-1, LENGTH//2, 2), (LENGTH//2, 0, 3)]
                possible = {}
                for c, f in enumerate(doors):
                    visited = {f: 0}
                    pq = [(0, f[0], f[1], f[2])]
                    while pq:
                        cost, fy, fx, side = heappop(pq)
                        if cost > visited.get((fy, fx, side), float('inf')):
                            continue
                        for next_side in range(4):
                            if (side, next_side) in paths[recursive[module][fy][fx]]:
                                dist = cost + paths[recursive[module][fy][fx]][(side, next_side)]
                                if dist < visited.get((fy, fx, next_side), float('inf')):
                                    visited[(fy, fx, next_side)] = dist
                                    heappush(pq, (dist, fy, fx, next_side))
                        dy, dx = dirs[side]
                        if fy+dy == LENGTH or fy+dy < 0 or fx+dx == LENGTH or fx+dx < 0:
                            continue
                        opp_side = opp[side]
                        if cost + 1 < visited.get((fy+dy, fx+dx, opp_side), float('inf')):
                            visited[(fy+dy, fx+dx, opp_side)] = cost + 1
                            heappush(pq, (cost + 1, fy+dy, fx+dx, opp_side))
                    for end_c, end_f in enumerate(doors):
                        if end_f in visited:
                            possible[(c, end_c)] = visited[end_f]
                next_paths[module] = possible
            paths = next_paths

        return paths['T'][(3, 1)]
    else:
        return "SUBMIT 23 stars for the FINAL STAR!"

content = open('12.txt').read().split('\n\n\n')
print("Part 1:", day12(content, True))
print("Part 2:", day12(content, False))
