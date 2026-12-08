seed,offset,length = [a[-1] for a in list(map(str.split,map(str.strip,open("input","r").readlines())))]

s = seed
i = 0
while len(s) < int(offset)+int(length):
    print(s)
    s = s + s[i:2*i+1][::-1]
    i+=1

print(s[int(offset)-1:int(offset)-1+int(length)])
