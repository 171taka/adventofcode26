# Day 10
import heapq
from collections import deque
def day10(content, p1):
    count = 1
    if p1:
        for graph in content:
            maze = graph.split('\n')
            for i in range(len(maze)):
                maze[i] = [x for x in maze[i]]
            def explore(x, y, path):
                if y < 0 or y >= len(maze): # Checks if x value is out of bounds 
                    return False
                if x < 0 or x >= len(maze[y]): # Checks if y value is out of bounds
                    return False
                if maze[y][x] == "#": # Checks if stickman is moving into a wall
                    return False
                if [x, y] in path: # Checks if the pathfinder is going through an area that has been already explored
                    return False
                if maze[y][x] == "S": # Checks if S has been reached
                    return path
                
                path.append([x,y]) # Adding the explored area to the path for the check above
                result = explore(x-1, y, path)
                if result != False:
                    return result
                result = explore(x+1, y, path)
                if result != False:
                    return result
                result = explore(x, y-1, path)
                if result != False:
                    return result
                result = explore(x, y+1, path)
                if result == False:
                    path.remove([x,y])
                return result

            starting_points = [(i, j) for i in range(0, len(maze)-1) for j in range(0, len(maze[i])-1) if maze[i][j] == '@']
            c = 0
            for s in starting_points:
                y, x = s
                c += len(explore(x, y, []))
            count *= c
        return count
    else:
        for graph in content:
            maze = [list(row) for row in graph.split('\n') if row]
            rows, cols = len(maze), len(maze[0])

            dist = [[999999] * cols for _ in range(rows)]
            q = deque()
            for y in range(rows):
                for x in range(cols):
                    if maze[y][x] == 'S':
                        dist[y][x] = 0
                        q.append((x, y))

            while q:
                x, y = q.popleft()
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= ny < rows and 0 <= nx < cols and maze[ny][nx] != '#':
                        if dist[ny][nx] > dist[y][x] + 1:
                            dist[ny][nx] = dist[y][x] + 1
                            q.append((nx, ny))

            start_bots = tuple(sorted((x, y) for y in range(rows) for x in range(cols) if maze[y][x] == '@'))

            def heuristic(bots):
                return max((dist[y][x] for x, y in bots), default=0)

            pq = [(heuristic(start_bots), 0, start_bots)]
            best_g = {start_bots: 0}

            while pq:
                f, g, bots = heapq.heappop(pq)

                if g > best_g.get(bots, 999999):
                    continue

                elif all(maze[y][x] == 'S' for x, y in bots):
                    count *= g
                    break
                else:
                    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        next_bots = []
                        for x, y in bots:
                            nx, ny = x + dx, y + dy
                            if 0 <= ny < rows and 0 <= nx < cols and maze[ny][nx] != '#':
                                next_bots.append((nx, ny))
                            else:
                                next_bots.append((x, y))

                        next_state = tuple(sorted(next_bots))
                        new_g = g + 1
                        if new_g < best_g.get(next_state, 999999):
                            best_g[next_state] = new_g
                            heapq.heappush(pq, (new_g + heuristic(next_state), new_g, next_state))

        return count


content = open('10.txt').read().split('\n\n')
print("Part 1:", day10(content, True))
print("Part 2:", day10(content, False))
