from math import prod

numbers = list(map(int, open("input", "r").readlines()))
unique_numbers = list(set(numbers))
count = {}
for n in unique_numbers:
    count[n] = numbers.count(n)

amounts = sorted(list(count.values()))[::-1][:3]
print(amounts)
ids = []
for k,v in count.items():
    if v in amounts: ids.append(k)

print(prod(ids))

