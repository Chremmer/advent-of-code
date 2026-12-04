import array as arr
import time

with open("input/day3.txt", "r", encoding="utf-8") as file:
    grid = []
    for line in file:
        chars = []
        for c in line:
            if c != '\n':
                chars.append(c)
        grid.append(chars)


    #print(grid)

    rows = len(grid)
    cols = len(grid[0])

    squares = 0

    for i in range(rows - 1):
        for j in range(cols - 1):
            if grid[i][j] == '#':
                diff = min(rows - i, cols - j)
                for check in range(1, diff):
                    if grid[i][j + check] == '#' and grid[i + check][j] == '#' and grid[i + check][j + check] == '#':
                        squares += 1 

    print("part 1: " + str(squares))

    maxCheck = max(rows, cols)

    rot_squares = 0
    for i in range(rows - 1):
            for j in range(cols - 1):
                if grid[i][j] == '#':
                    diff = min(rows - i, cols - j)
                    for check in range(1, maxCheck):
                        for rot in range(check):
                            if i + check - rot >= rows or i + rot >= rows or i + check >= rows or j + check - rot >= cols or j - rot < 0:
                                continue
                            if grid[i + rot][j + check - rot] == '#' and grid[i + check - rot][j - rot] == '#':
                                if rot == 1 and grid[i + check][j + check - rot - 1] == '#':                                    
                                    rot_squares += 1
                                if rot != 1 and grid[i + check][j + check - 2 * rot] == '#':
                                    rot_squares += 1

    print("part 2: " + str(rot_squares))
