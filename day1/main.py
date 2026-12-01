ids_input = [int(line.strip()) for line in open("input.txt").readlines() if line.strip() != ""]

ids = {}

for id in ids_input:
    if id in ids:
        ids[id] += 1
    else:
        ids[id] = 1


# FIRST STAR
result1 = 1
for i in range(3):
    result1 *= sorted(ids.items(), key=lambda x: x[1], reverse=True)[i][0]

# SECOND STAR
result2 = 1
for i in range(3):
    result2 *= sorted(ids.items(), key=lambda x: x[1])[i][0]


print(f"First star: {result1}")
print(f"Second star: {result2}")