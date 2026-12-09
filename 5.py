# Day 5
from collections import deque
def day5(content, p1):
    if p1:
        count = 0
        nums = []
        for i in range(len(content)):
            for j in range(len(content)):
                for k in range(len(content)):
                    total = ''    
                    total = rules(rules(rules(total, content[i]), content[j]), content[k])
                    
                    if len(total) == 0 or int(total) in nums:
                        pass
                    else:
                        count += int(total)
                        nums.append(int(total))
        return count
    visited = {'0'}
    queue = deque([('0', 0)]) 

    while queue:
        total, steps = queue.popleft()

        for rule in content:
            nxt = rules(total, rule, p1=p1)
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, steps + 1))

    return sum(int(x) for x in visited)

def rules(total, rule, p1=True):
    t = total
    match rule:
        case 'oct':
            if len(total) == 0:
                pass
            else:
                t = str(oct(int(total))).removeprefix('0o')

        case '1->9':
            if len(total) == 0:
                pass
            else:
                t = total.replace('1', '9')

        case '/3':
            if len(total) == 0:
                pass
            else:
                t = str(int(total) // 3)

        case '6':
            t = '6' if total in ('', '0') else total + '6'

        case '*5':
            if len(total) == 0:
                pass
            else:
                t = str(int(total) * 5)

        case '9':
            t = '9' if total in ('', '0') else total + '9'

        case '0->2':
            if len(total) == 0:
                t += '2'
            else:
                t = total.replace('0', '2')

        case '*9':
            if len(total) == 0:
                pass
            else:
                t = str(int(total) * 9)

        case 'bksp':
            if len(total) == 0:
                pass
            else:
                t = total[:-1]
    if len(t) == 0:
        return '0'
    if not p1 and int(t) >= 10000:
        return total
    else:
        return t
                    
content = open('5.txt').read().split()
print("Part 1:", day5(content, True))
print("Part 2:", day5(content, False))
