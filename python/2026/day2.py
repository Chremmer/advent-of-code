

def get_diff(curr, next):
    currVal = get_val(curr)
    nextVal = get_val(next)

    if nextVal <= currVal:
        nextVal += 6

    return nextVal - currVal

def get_val(color):
    if color == 'r':
        return 1
    if color == 'o':
        return 2
    if color == 'y':
        return 3
    if color == 'g':
        return 4
    if color == 'b':
        return 5
    return 6

dist = 0
current = 'r'

with open("input/day2.txt", "r", encoding="utf-8") as file:
    for line in file:
        for c in line:
            dist += get_diff(current, c)
            current = c

print(dist)

numR = 0
numO = 0
numY = 0
numG = 0
numB = 0
numV = 0
with open("input/day2.txt", "r", encoding="utf-8") as file:
    for line in file:
        for c in line:
            if c == 'r':
                numR += 1
            if c == 'o':
                numO += 1
            if c == 'y':
                numY += 1
            if c == 'g':
                numG += 1
            if c == 'b':
                numB += 1
            if c == 'v':
                numV += 1

distTraveled = 0
if(numR > 0):
    distTraveled = numR * 6
if(numO > 0):
    distTraveled += 5
    if(numO > 1):
        distTraveled += (numO - 1) * 6
if(numY > 0):
    if(numO > 0):
        distTraveled += 5
    else:
        distTraveled += 4
    if(numY > 1):
        distTraveled += (numY - 1) * 6
if(numG > 0):
    if(numY > 0):
        distTraveled += 5
    elif(numO > 0):
        distTraveled += 4
    else:
        distTraveled += 3
    if(numG > 1):
        distTraveled += (numG - 1) * 6
if(numB > 0):
    if(numG > 0):
        distTraveled += 5
    elif(numY > 0):
        distTraveled += 4
    elif(numO > 0):
        distTraveled += 3
    else:
        distTraveled += 2
    if(numB > 1):
        distTraveled += (numB - 1) * 6
if(numV > 0):
    if(numB > 0):
        distTraveled += 5
    elif(numG > 0):
        distTraveled += 4
    elif(numY > 0):
        distTraveled += 3
    elif(numO > 0):
        distTraveled += 2
    else:
        distTraveled += 1
    if(numV > 1):
        distTraveled += (numV - 1) * 6

print(distTraveled)