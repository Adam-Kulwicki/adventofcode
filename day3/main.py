forest = open("input.txt").read().splitlines()

# FIRST STAR

howmuch = 0
rows = len(forest)
cols = len(forest[0])

for i in range(rows-1):
    for j in range(cols-1):
        if forest[i][j] != "#":
            continue
        for k in range(1,len(forest[i])):
            vector1 = (0,k)
            vector2 = (k,0)
            vector3 = (k,k)
            if i+k < rows and j+k < cols:
                if (
                    forest[i+vector1[0]][j+vector1[1]]
                    == forest[i+vector2[0]][j+vector2[1]]
                    == forest[i+vector3[0]][j+vector3[1]]
                    == "#"
                ):
                    howmuch += 1 

print(howmuch)

# SECOND STAR

howmuch = 0
rows = len(forest)
cols = len(forest[0])

for i in range(rows - 1):
    for j in range(cols - 1):
        if forest[i][j] != "#":
            continue
        for k in range(1, min(rows, cols - j)):
            for l in range(0, k):
                vector1 = (k - l, l)
                vector2 = (k - 2 * l, k)
                vector3 = (-l, k - l)
                if (
                    0 <= i + vector1[0] < rows
                    and 0 <= i + vector2[0] < rows
                    and 0 <= i + vector3[0] < rows
                    and 0 <= j + vector1[1] < cols
                    and 0 <= j + vector2[1] < cols
                    and 0 <= j + vector3[1] < cols
                ):
                    if (
                        forest[i + vector1[0]][j + vector1[1]]
                        == forest[i + vector2[0]][j + vector2[1]]
                        == forest[i + vector3[0]][j + vector3[1]]
                        == "#"
                    ):
                        howmuch += 1


print(howmuch)