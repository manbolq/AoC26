def get_coord(n, ordered):
    for i, diag in enumerate(ordered):
        if n in diag:
            if i <= len(ordered)//2 + 1:
                x = diag.index(n)
                y = len(ordered)//2 - i + diag.index(n)
            else:
                x = diag.index(n) + (i - len(ordered)//2)
                y = diag.index(n)
    return (x, y)

input = list(map(str.strip, open("input","r").readlines()))
pos1 = (47, 30)
pos2 = (29, 59)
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

L =  int(len(connections)**(1/2))

corners = []
for start in connections:
    if len(connections[start]) == 2:
        corners.append(start)

for corner in corners:
    # print(corner)
    ordered = []
    ordered.append([corner])
    ordered.append(list(connections[corner]))

    while len(ordered[-1]) > 1:
        new_layer = []
        if len(ordered) < L:
            for i in range(len(ordered[-1])-1):
                mid = connections[ordered[-1][i]].difference(set(ordered[-2])).intersection(connections[ordered[-1][i+1]]).pop()
                left = connections[ordered[-1][i]].difference(set(ordered[-2])).difference({mid}).pop()
                right = connections[ordered[-1][i+1]].difference(set(ordered[-2])).difference({mid}).pop()
                for point in [left, mid, right]:
                    if point not in new_layer:
                        new_layer.append(point)
        else:
            for i in range(len(ordered[-1])-1):
                new_layer.append(connections[ordered[-1][i]].intersection(connections[ordered[-1][i+1]]).difference(set(ordered[-2])).pop())

        ordered.append(new_layer)
    # print(ordered)

    real_pos1 = get_coord("1", ordered)
    real_pos1_inverted = (real_pos1[1], real_pos1[0])
    real_pos2 = get_coord("2", ordered)
    real_pos2_inverted = (real_pos2[1], real_pos2[0])
    real_pos2026 = get_coord("2026", ordered)
    real_pos2026_inverted = (real_pos2026[1], real_pos2026[0])

    # print(real_pos1, real_pos2, real_pos2026)
    # print(real_pos1_inverted, real_pos2_inverted, real_pos2026_inverted)

    if pos1[0] - real_pos1[0] == pos2[0] - real_pos2[0] and pos1[1]-real_pos1[1]==pos2[1]-real_pos2[1]:
        offset = (pos1[0]-real_pos1[0], pos1[1]-real_pos1[1])
        print(real_pos2026[0]+offset[0], real_pos2026[1]+offset[1])
    if pos1[0]-real_pos1_inverted[0] == pos2[0]-real_pos2_inverted[0] and pos1[1]-real_pos1_inverted[1]==pos2[1]-real_pos2_inverted[1]:
        offset = (pos1[0]-real_pos1_inverted[0], pos1[1]-real_pos1_inverted[1])
        print(real_pos2026_inverted[0]+offset[0], real_pos2026_inverted[1]+offset[1])



        

