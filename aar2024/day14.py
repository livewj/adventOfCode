import re

# Analytical solution (bug)
def find_final_pos(x0, y0, xmax, ymax, vx, vy, s):
    x = x0 + s*vx
    if x > xmax:
        mod = x // 11
        diff = x - 11*mod
        x = diff
    elif x < 0:
        mod = abs(x) // 11
        diff = abs(x) - 11*mod
        x = xmax - diff + 1
    y = y0 + s*vy
    if y < 0:
        mod = abs(y) // 7
        diff = abs(y) - 7*mod
        y = ymax - diff + 1
    elif y > ymax:
        mod = y // 7
        diff = y - 7*mod
        y = diff
    return [x, y]

document = open('day14.txt')
lines = document.readlines()
pattern = r"-?\d+"
final_pos_brute = []
seconds = 100
# xmax = 10
# ymax = 6
xmax = 100
ymax = 102


for line in lines:
    numbers = [int(num) for num in re.findall(pattern, line)]
    x0 = numbers[0]
    y0 = numbers[1]
    vx = numbers[2]
    vy = numbers[3]
    #final_pos.append(find_final_pos(x0, y0, xmax, ymax, vx, vy, seconds))
    #Brute force method
    for s in range(1, seconds + 1):
        x_next = x0 + vx
        if x_next > xmax: #10
            diff = x_next - xmax
            x_next = diff - 1
        elif x_next < 0:
            x_next = xmax - abs(x_next) + 1
        y_next = y0 + vy
        if y_next < 0:
            y_next = ymax - abs(y_next) + 1
        elif y_next > ymax: #6
            diff = y_next - ymax
            y_next = diff - 1
        # update current position
        x0 = x_next
        y0 = y_next
    final_pos_brute.append([x_next, y_next])

middle_line_x = xmax/2
middle_line_y = ymax/2

quadrant_1 = [robot for robot in final_pos_brute if robot[0] < middle_line_x and robot[1] < middle_line_y]
quadrant_2 = [robot for robot in final_pos_brute if robot[0] > middle_line_x and robot[1] < middle_line_y]
quadrant_3 = [robot for robot in final_pos_brute if robot[0] < middle_line_x and robot[1] > middle_line_y]
quadrant_4 = [robot for robot in final_pos_brute if robot[0] > middle_line_x and robot[1] > middle_line_y]

safety_factor = len(quadrant_1)*len(quadrant_2)*len(quadrant_3)*len(quadrant_4)
print(safety_factor)