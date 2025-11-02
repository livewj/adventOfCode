import re

document = open('day13.txt', 'r')
claw_machine = document.read().split('\n\n')
solutions = { 'A': [], 'B': []}
for machine in claw_machine:
    lines = machine.split('\n')
    button_A = re.findall(r'\d+', lines[0])
    button_B = re.findall(r'\d+', lines[1])
    a11 = int(button_A[0])
    a12 = int(button_B[0])
    a21 = int(button_A[1])
    a22 = int(button_B[1])
    prize = re.findall(r'\d+', lines[2])
    b1 = int(prize[0]) + 10000000000000
    b2 = int(prize[1]) + 10000000000000

    x = (b1*a22 - a12*b2)/(a11*a22 - a21*a12)
    y = (b2 - x*a21)/a22

    if x.is_integer() and y.is_integer():
        solutions['A'].append(x)
        solutions['B'].append(y)

tokens = sum(3*solutions['A']) + sum(solutions['B'])
print(tokens)