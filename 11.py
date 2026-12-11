# Day 11
def day11(content, p1):
    if p1:
        acc = 2026
        for line in content:
            _, ins = line.strip().split(' = ')
            if 'if' in ins.split():
                p, cond = ins.strip().split(' if ')
                p, cond = p.split(), cond.split()
            else:
                p = ins.split()
                cond = []
            if len(line.split()) != 9:
                match p[1]:
                    case '-':
                        acc = int(p[0]) - acc
                    case '+':
                        acc += int(p[2])
            else:
                if cond[1] == '>' and acc > int(cond[2]):
                    match p[1]:
                        case '-':
                            acc = int(p[0]) - acc
                        case '+':
                            acc += int(p[2])
                elif cond[1] == '<' and acc < int(cond[2]):
                    match p[1]:
                        case '-':
                            acc = int(p[0]) - acc
                        case '+':
                            acc += int(p[2])
        return acc       
    else:
        queue = [(2026, 2026)]
        for line in reversed(content):
            _, ins = line.strip().split(' = ')
            if 'if' in ins.split():
                p, cond = ins.strip().split(' if ')
                p, cond = p.split(), cond.split()
            else:
                p = ins.split()
                cond = []
            
            next_queue = []
            for l, h in queue:
                if not cond:
                    if p[1] == '-': # prev = val - curr
                        next_queue.append((int(p[0]) - h, int(p[0]) - l))
                    elif p[1] == '+':
                        next_queue.append((l - int(p[2]), h - int(p[2])))
                else:
                    # run operation
                    if p[1] == '-': # prev = val - curr
                        prev_l, prev_h = int(p[0]) - h, int(p[0]) - l
                    elif p[1] == '+':
                        prev_l, prev_h = l - int(p[2]), h - int(p[2])
                    
                    if cond[1] == '>':
                        l2 = max(prev_l, int(cond[2])+1)
                        if l2 <= prev_h:
                            next_queue.append((l2, prev_h))
                        h2 = min(h, int(cond[2]))
                        if l <= h2:
                            next_queue.append((l, h2))
                    elif cond [1] == '<':
                        h2 = min(prev_h, int(cond[2]) -1 )
                        if prev_l <= h2:
                            next_queue.append((prev_l, h2))
                        l2 = max(l, int(cond[2]))
                        if l2 <= h:
                            next_queue.append((l2, h))
            if next_queue:
                next_queue.sort()
                print(next_queue)
                final_queue = [next_queue[0]]
                for lc, hc in next_queue[1:]:
                    prev_lc, prev_hc = final_queue[-1]
                    if lc <= prev_hc +1:
                        final_queue[-1] = (prev_lc, max(prev_hc, hc))
                    else:
                        final_queue.append((lc, hc))
                queue = final_queue
            else:
                queue = []
    return sum(h -l + 1 for l,h in queue)
                        
content = open('11.txt').read().splitlines()
print("Part 1:", day11(content, True))
content = open('11.txt').read().splitlines()
print("Part 2:", day11(content, False))

### Cheap Solution for P1 ###
#acc = 2026
#for line in content:
    #if 'if' in line.split():
        #line += ' else acc'
    #exec(line)
#print("Part 1:", acc)
