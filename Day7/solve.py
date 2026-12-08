instructions = list(map(str.strip, open("input","r").readlines()))
coordinates = {}

while "SHOVEL" not in coordinates:
    for ins in instructions.copy():
        if "is at" in ins:
            coordinates[ins.split()[0]] = tuple(map(int, ins.split()[-1].split(",")))
        if "from" in ins:
            dx, dy = tuple(map(int, ins.split()[2].split(",")))
            if ins.split()[0] in coordinates:
                coordinates[ins.split()[-1]] = (coordinates[ins.split()[0]][0] - dx, coordinates[ins.split()[0]][1] - dy)
            elif ins.split()[-1] in coordinates:
                coordinates[ins.split()[0]] = (coordinates[ins.split()[-1]][0] + dx, coordinates[ins.split()[-1]][1] + dy)
        if "between" in ins:
            m, l, r = ins.split()[0], ins.split()[3], ins.split()[5]
            if l in coordinates and r in coordinates:
                coordinates[m] = ((coordinates[l][0]+coordinates[r][0])//2, (coordinates[l][1]+coordinates[r][1])//2)
            elif m in coordinates and l in coordinates:
                coordinates[r] = (2*coordinates[m][0]-coordinates[l][0], 2*coordinates[m][1]-coordinates[l][1])
            elif m in coordinates and r in coordinates:
                coordinates[l] = (2*coordinates[m][0]-coordinates[r][0], 2*coordinates[m][1]-coordinates[r][1])

print(coordinates["SHOVEL"])
            
        
