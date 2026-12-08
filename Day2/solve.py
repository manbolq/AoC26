input = "r" + open("input", "r").read()
waypoints = ["r","o","y","g","b","v"]
distance = 0
for i in range(1, len(input)):
    distance += (waypoints.index(input[i]) - waypoints.index(input[i-1]) - 1) % 6 + 1

print(distance)