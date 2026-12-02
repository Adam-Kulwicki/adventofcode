colors = "roygbv"
program = open("program.txt").read().strip()
pos = 0

def get_distance(program, distance = 0):
    instruction = 0

    while instruction < len(program):
        next_color = program[instruction]
        instruction += 1

        if colors[distance%len(colors)] == next_color:
            distance += 6
        else: 
            for i in range(len(colors)):
                if colors[(distance + i) % len(colors)] == next_color:
                    distance += i
    return distance

# FIRST STAR

print(get_distance(program))

# SECOND STAR

distance = 0
pos = 0

program = open("program.txt").read().strip()
nexts = "rvbgyo"

program_longest = ""

for i in range(len(nexts)):
    for letter in sorted(program):
        if letter == nexts[i]:
            program_longest += letter

print(get_distance(program_longest))

