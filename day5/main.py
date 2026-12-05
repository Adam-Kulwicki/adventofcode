def append(current_num, input):
    return current_num * 10 + int(input)

def multiply(current_num, input):
    input = int(str(input)[1])
    return current_num * input

def devide(current_num, input):
    input = int(str(input)[1])
    return current_num // input

def replace(current_num, input):
    current_num = str(current_num)
    input = input.split("->")

    for i in range(len(current_num)):
        if current_num[i] == input[0]:
            current_num = current_num[:i] + input[1] + current_num[i+1:]

    return int(current_num)

def octal(current_num):
    return int(oct(current_num)[2:])

def bksp(current_num):
    return current_num // 10

LIMIT = 10000

def step(current_num, button):
    if button == 'oct':
        next_num = octal(current_num)
    elif button == 'bksp':
        next_num = bksp(current_num)
    elif '->' in button:
        next_num = replace(current_num, button)
    elif '*' in button:
        next_num = multiply(current_num, button)
    elif '/' in button:
        next_num = devide(current_num, button)
    else:
        next_num = append(current_num, button)

    return next_num if next_num < LIMIT else current_num

def run(buttons):
    current_num = 0
    for button in buttons:
        current_num = step(current_num, button)
    return current_num

buttons_all = [input[1:-1] for input in open("input.txt").read().split()]

import itertools

# FIRST STAR
possible_results = set()

for length in range(1, 4):
    for buttons in itertools.product(buttons_all, repeat=length):
        possible_results.add(run(buttons))

       
print(sum(possible_results))

# SECOND STAR
from collections import deque

visited = {0}
queue = deque([0])

while queue:
    current_num = queue.popleft()
    for button in buttons_all:
        next_num = step(current_num, button)
        if next_num not in visited:
            visited.add(next_num)
            queue.append(next_num)

print(sum(visited))
