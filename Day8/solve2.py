from math import ceil

seed,offset,length = [a[-1] for a in list(map(str.split,map(str.strip,open("input","r").readlines())))]
offset = int(offset) + 100000000000000
length = int(length)

def get_step(n):
    return 2*((ceil((1+8*n)**(1/2)))//2) // 2


pw = ""
for o in range(offset, offset+length):
    # while o > len(seed):
    for _ in range(10):
        print(o)
        s = get_step(o - len(seed)) if o > len(seed) else o
        o = (s*(s+1))//2 - (o-len(seed)) + s if o > len(seed) else o

    pw += seed[o-1]

print(pw)

