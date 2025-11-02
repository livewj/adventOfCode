from itertools import product

document = open('day7.txt', 'r')
lines = document.readlines()

test_values = []
equations = []
for line in lines:
    data = line.split()
    test_values.append(int(data[0][:len(data[0])-1]))
    equations.append(list(int(number) for number in data[1:]))

def add(a, b):
    return a + b

def mul(a, b):
    return a * b

def concat(a, b):
    a = str(a)
    b = str(b)
    return int(a + b)

def translate(a, operator, b):
    if operator == '+':
        return add(a, b)
    if operator == '*':
        return mul(a, b)
    if operator == '||':
        return concat(a, b)

# creates list of possible configurations of operators
# n = number of operators in equation
def create_configurations(n, operators):
    configurations = list(product(operators, repeat=n))
    return configurations

operators = ['+', '*', '||']
total_calibration_result = 0

for idx, equation in enumerate(equations):
    test_value = test_values[idx]
    n = len(equation) - 1
    configurations = create_configurations(n, operators)
    for configuration in configurations:
        result = equation[0]
        for i in range(n):
            result = translate(result, configuration[i], equation[i+1])
        if result == test_value:
            total_calibration_result += result
            break

print(total_calibration_result)
#part 1: 975671981569
#part 2: 223472064194845