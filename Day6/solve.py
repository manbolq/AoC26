input = list(map(str.strip, open("input","r").readlines()))
# input = list(map(str.strip, open("testinput","r").readlines()))
connections = {}
for connection in input:
    start, ends = connection.split("-")
    ends = ends.split(",")
    for end in ends:
        if start in connections:
            connections[start].add(end)
        else:
            connections[start] = {end}
        if end in connections:
            connections[end].add(start)
        else:
            connections[end] = {start}

while len(connections) > 1:
    for start in connections.copy():
        if len(connections[start]) < 4:
            connections.pop(start)
    for start in connections:
        ends = connections[start].copy()
        for end in ends:
            if end not in connections:
                connections[start].remove(end)

print(list(connections.keys())[0])