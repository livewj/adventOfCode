import re
import itertools

data = open('day3.txt', 'r')
lines = data.readlines()

pattern = r'mul\(\d{1,3},\d{1,3}\)'
result = 0
for line in lines:
    instructions = re.findall(pattern, line)
    print(instructions)
    for instruction in instructions:
        split = instruction.split(',')
        numbers = []
        for s in split:
            numbers.append(re.findall(r'\d{1,3}', s))
        flattened = list(itertools.chain.from_iterable(numbers))
        result += int(flattened[0])*int(flattened[1])

print(result)

#part 2
one_line = ''
for line in lines:
    one_line += line

relevant = []
do = one_line.split('do()')
for element in do:
    rel = element.split('don\'t()')
    relevant.append(rel[0])

pattern = r'mul\(\d{1,3},\d{1,3}\)'
result = 0
for e in relevant:
    instructions = re.findall(pattern, e)
    for instruction in instructions:
        split = instruction.split(',')
        numbers = []
        for s in split:
            numbers.append(re.findall(r'\d{1,3}', s))
        flattened = list(itertools.chain.from_iterable(numbers))
        result += int(flattened[0])*int(flattened[1])

print(result)