input = "r" + open("input", "r").read()
waypoints = ["r","o","y","g","b","v"]
max_order = [waypoints[0]] + waypoints[1:][::-1]
ordered_input = [o[0] for o in sorted([(i, max_order.index(i)) for i in input], key=lambda x:x[1])]

distance = 0
for i in range(1, len(ordered_input)):
    distance += (waypoints.index(ordered_input[i]) - waypoints.index(ordered_input[i-1]) - 1) % 6 + 1

print(distance)