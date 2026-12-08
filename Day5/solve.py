def append_X(X): return lambda n: 10*n+X
def swap_X_Y(X, Y): return lambda n: int(str(n).replace(str(X), str(Y)))
def divide_by(X): return lambda n: n//X
def mult_by(X): return lambda n: n*X
def bksp(n): return n//10
def _oct(n): return int(oct(n)[2:])
def nothing(n): return n

total = set()
buttons = [append_X(9), append_X(3), swap_X_Y(0,4), divide_by(3), mult_by(6), bksp, mult_by(9), _oct, swap_X_Y(1,9), nothing]
# buttons = [append_X(9), mult_by(9), divide_by(2), swap_X_Y(1,9), _oct, bksp]
for f in buttons:
    for g in buttons:
        for h in buttons:
            total.add(f(g(h(0))))

print(sum(total))
