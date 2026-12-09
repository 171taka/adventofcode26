# Day 9 GRAPHS AGAIN :SOB:
import sys
sys.setrecursionlimit(100000)

def day9(content, p1):
    base_time = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0}
    # movement flags (up, down, left, right
    movement_allowed = {
        '|': [True, True, False, False],
        '-': [False, False, True, True],
        'F': [False, True, False, True],
        'J': [True, False, True, False],
        '7': [False, True, True, False],
        'L': [True, False, False, True],
    }
    for i in range(len(content)):
        content[i] = [x for x in content[i]]

    # Solve for the graph.
    flag = True
    if p1:
        while flag == True:
            flag = False
            for i in range(len(content)):
                for j in range(len(content)):
                    #print(content[i][j], content, i, j)
                    if content[i][j] != '.':
                        continue
                    tile_prob = []
                    # Up block
                    if i - 1 < 0:
                        tile_prob.append(False)
                    elif content[i - 1][j] in ['#', 'L', 'J', '-']:
                        tile_prob.append(False)
                    else:
                        if j - 1 >= 0 and j + 1 < len(content[i]) and content[i][j - 1] in ['-', 'F', 'L'] and content[i][j + 1] in ['-', '7', 'J']:
                            tile_prob.append(False)
                        elif content[i - 1][j] in ['|', 'F', '7']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                    # Down block
                    if i + 1 >= len(content):
                        tile_prob.append(False)
                    elif content[i + 1][j] in ['#', 'F', '7', '-']:
                        tile_prob.append(False)
                    else:
                        if j - 1 >= 0 and j + 1 < len(content[i]) and content[i][j - 1] in ['-', 'F', 'L'] and content[i][j + 1] in ['-', '7', 'J']:
                            tile_prob.append(False)
                        elif content[i + 1][j] in ['|', 'L', 'J']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                    # Left block
                    if j - 1 < 0:
                        tile_prob.append(False)
                    elif content[i][j - 1] in ['#', '7', 'J', '|']:
                        tile_prob.append(False)
                    else:
                        if i - 1 >= 0 and i + 1 < len(content) and content[i - 1][j] in ['|', 'F', '7'] and content[i + 1][j] in ['|', 'L', 'J']:
                            tile_prob.append(False)
                        elif content[i][j - 1] in ['-', 'F', 'L']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                    # Right block
                    if j + 1 >= len(content[i]):
                        tile_prob.append(False)
                    elif content[i][j + 1] in ['#', 'F', 'L', '|']:
                        tile_prob.append(False)
                    else:
                        if i - 1 >= 0 and i + 1 < len(content) and content[i - 1][j] in ['|', 'F', '7'] and content[i + 1][j] in ['|', 'L', 'J']:
                            tile_prob.append(False)
                        elif content[i][j + 1] in ['-', '7', 'J']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                    # Solve
                    matches = []
                    for key in movement_allowed:
                        if all(tile_prob[k] is None or movement_allowed[key][k] == tile_prob[k] for k in range(4)):
                            matches.append(key)
                    if len(matches) == 1 and content[i][j] == '.':
                        content[i][j] = matches[0]
                        flag = True
    else:
        total_tiles = sum(1 for row in content for ch in row if ch != '#')

        # dfs modified...
        def solve(grid):
            changed = []
            best_cell = None
            best_matches = None

            while True:
                progressed = False
                best_cell = None
                best_matches = None
                
                for i in range(len(grid)):
                    for j in range(len(grid[i])):
                        if grid[i][j] != '.':
                            continue

                        tile_prob = []
                        # Up Block
                        if i - 1 < 0 or grid[i - 1][j] in ['#', 'L', 'J', '-']:
                            tile_prob.append(False)
                        elif grid[i - 1][j] in ['|', 'F', '7']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                        # Down Block
                        if i + 1 >= len(grid) or grid[i + 1][j] in ['#', 'F', '7', '-']:
                            tile_prob.append(False)
                        elif grid[i + 1][j] in ['|', 'L', 'J']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                        # Left Block
                        if j - 1 < 0 or grid[i][j - 1] in ['#', '7', 'J', '|']:
                            tile_prob.append(False)
                        elif grid[i][j - 1] in ['-', 'F', 'L']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                        # Right Block
                        if j + 1 >= len(grid[i]) or grid[i][j + 1] in ['#', 'F', 'L', '|']:
                            tile_prob.append(False)
                        elif grid[i][j + 1] in ['-', '7', 'J']:
                            tile_prob.append(True)
                        else:
                            tile_prob.append(None)

                        matches = [key for key, flags in movement_allowed.items() if all(tile_prob[k] is None or flags[k] == tile_prob[k] for k in range(4))]

                        # undo if dead end
                        if len(matches) == 0:
                            for r, c in changed:
                                grid[r][c] = '.'
                            return False

                        if len(matches) == 1:
                            grid[i][j] = matches[0]
                            changed.append((i, j))
                            progressed = True
                        elif best_matches is None or len(matches) < len(best_matches):
                            best_cell = (i, j)
                            best_matches = matches

                if not progressed:
                    break

            # do the change for '.'
            visited = set()
            for r in range(len(grid)):
                for c in range(len(grid[r])):
                    if grid[r][c] in ['#', '.'] or (r, c) in visited:
                        continue
                    comp = []
                    stack = [(r, c)]
                    visited.add((r, c))
                    is_closed = True
                    while stack:
                        cr, cc = stack.pop()
                        comp.append((cr, cc))
                        flags = movement_allowed[grid[cr][cc]]
                        neighbors = [
                            (cr - 1, cc, flags[0]),
                            (cr + 1, cc, flags[1]),
                            (cr, cc - 1, flags[2]),
                            (cr, cc + 1, flags[3]),
                        ]
                        for nr, nc, connected in neighbors:
                            if not connected:
                                continue
                            if grid[nr][nc] == '.':
                                is_closed = False
                            elif (nr, nc) not in visited:
                                visited.add((nr, nc))
                                stack.append((nr, nc))
                    if is_closed and len(comp) < total_tiles:
                        for rr, cc in changed:
                            grid[rr][cc] = '.'
                        return False

            #1 valid loop
            if best_cell is None:
                return True

            #2 branch on the most promising point
            bi, bj = best_cell
            for m in best_matches:
                grid[bi][bj] = m
                if solve(grid):
                    return True
                grid[bi][bj] = '.'

            for r, c in changed:
                grid[r][c] = '.'
            return False

        solve(content)

    # Solve for time
    t = 0
    for i in range(len(content)):
        for j in range(len(content[i])):
            t += base_time[content[i][j]] * (i + j*1000 + 1)
    return t

content = open('9.txt').read().splitlines()
print("Part 1:", day9(content, True))
print("Part 2:", day9(content, False)) # Sol: 8759181379 (TAKES 5 MINUTES :SOB:)

# DONT USE THIS SOLUTION IT TAKES TOO LONG :SOB:
