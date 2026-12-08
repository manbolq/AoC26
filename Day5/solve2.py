def append_X(X): return lambda n: 10*n+X
def swap_X_Y(X, Y): return lambda n: int(str(n).replace(str(X), str(Y)))
def divide_by(X): return lambda n: n//X
def mult_by(X): return lambda n: n*X
def bksp(n): return n//10
def _oct(n): return int(oct(n)[2:])
def nothing(n): return n

buttons = [append_X(9), append_X(3), swap_X_Y(0,4), divide_by(3), mult_by(6), bksp, mult_by(9), _oct, swap_X_Y(1,9)]
# buttons = [append_X(9), mult_by(9), divide_by(2), swap_X_Y(1,9), _oct, bksp]

def branch(n):
    return set(f(n) if f(n) <= 9999 else 0 for f in buttons)

all_numbers = [{0}]

while len(all_numbers[-1]) > 0:
    previous_numbers = all_numbers[-1]
    new_numbers = set()
    for n in previous_numbers:
        new_numbers = new_numbers.union(branch(n))
    for pns in all_numbers:
        new_numbers = new_numbers.difference(pns)
    all_numbers.append(new_numbers)

total = 0
for an in all_numbers:
    total += sum(an)

print(total)

