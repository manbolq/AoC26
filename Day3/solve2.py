input = list(map(str.strip, open("input","r").readlines()))
# input = list(map(str.strip, open("testinput","r").readlines()))
N = len(input)
M = len(input[0])

s = 0
for k in range(N):
    for i in range(M):
        if input[k][i] == "#":
            for c in range(1, M - i):
                for r in range(N - k):
                    if k+c+r < N and 0<=i-r<M and input[k+r][i+c] == input[k+c][i-r] == input[k+c+r][i+c-r] == "#":
                        s += 1
print(s)

