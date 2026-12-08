input = list(map(str.strip, open("input","r").readlines()))
# input = list(map(str.strip, open("testinput","r").readlines()))
N = len(input)
M = len(input[0])

s = 0
for k in range(N-1):
    for i in range(M-1):
        for j in range(i+1, M):
            if input[k][i] == input[k][j] == "#":
                try:
                    if input[k+j-i][i] == input[k+j-i][j] == "#":
                        s += 1
                except: pass

print(s)