# Day 8
import math
def day8(content, p1):
    seed = content[0]
    start = int(content[1])
    length = int(content[2])
    if p1:
        i = 0
        while len(seed) < start + length:
            seed += seed[i:i+i+1][::-1]
            i += 1
        return seed[start-1:start+length-1]
    i = 0
    start += 100000000000000 # 15 million times this code runs
    """ # takes a few decades
    while len(seed) < start + length:
        seed += seed[i:i+i+1][::-1]
        i += 1
        print(i)
    return seed[start-1:start+length-1]
    """
    code = ''
    for i in range(start-1, start+length-1):
        while i >= len(seed):
            # determine an equation for zero index above the length of the seed
            # reverse
            # length of seed = seed_length + sum from 1 to (k+1) or (k+1)(k+2)/2 for step k
            # prev seed length = seed_length + sum from 1 to (k) or k(k+1)/2 for step k
            # new indexes can only be between such lengths.
            # for index 'j', can only be between these two bounds.
            # j = 5 + (k+1)(k+2)/2
            # 2j = k^2 + 3k + 12
            # k = -3/2 + math.isqrt(8*i - 63)/2
            k = (math.isqrt(8*i - (len(seed)*8 - 1)) - 1)//2
            s = len(seed) + (k)*(k+1)//2 
            i = 2*k - i + s # unreverses
        code += seed[i]
    return code  

        
content = open('8.txt').read().splitlines()
print("Part 1:", day8(content, True)) # wsqgsvgdwsvmtdws
print("Part 2:", day8(content, False))
