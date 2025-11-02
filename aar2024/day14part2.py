import re
from PIL import Image

def has_unique_elements(lst):
    seen = set()  # To store unique elements as tuples
    for sublist in lst:
        tuple_form = tuple(sublist)  # Convert list to tuple
        if tuple_form in seen:
            return False  # Duplicate found
        seen.add(tuple_form)

    return True  # All elements are unique

document = open('day14.txt')
lines = document.readlines()
pattern = r"-?\d+"
final_pos_brute = []
seconds = 10000
xmax = 100
ymax = 102

numbers = []
for line in lines:
    numbers.append([int(num) for num in re.findall(pattern, line)])

positions = [[] for i in range(len(numbers))] # [[robot1 pos 1, robot1 pos2], [robot2 pos1, robot2 pos2], ...]

for r, num in enumerate(numbers): # for hver robot
    print(r)
    x0 = num[0]
    y0 = num[1]
    vx = num[2]
    vy = num[3]
    for s in range(1, seconds + 1): # finn posisjonen etter sec + 1 sek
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

        # lagre robotens posisjon etter s sek
        positions[r].append([x_next, y_next])

        # update current position
        x0 = x_next
        y0 = y_next


for sec in range(seconds):
    all_robots = [sublist[sec] for sublist in positions] #position of all robots after i + 1 seconds

    # check if all robots are in a unique location
    if has_unique_elements(all_robots):
        # create map
        map = []
        for i in range(103):
            map.append(['.' for _ in range(101)])

        # add into map
        for final_pos in all_robots: #[x (col), y (row)]
            map[final_pos[1]][final_pos[0]] = 'x'

        #generate image from map
        # Dimensions of the grid
        rows = len(map)
        cols = len(map[0])

        # Image parameters
        cell_size = 20  # Size of each cell in pixels
        img_width = cols * cell_size
        img_height = rows * cell_size

        # Create a new blank image (white background)
        img = Image.new("RGB", (img_width, img_height), "white")
        pixels = img.load()

        # Draw the grid
        for row_idx, row in enumerate(map):
            for col_idx, cell in enumerate(row):
                if cell == "x":  # Draw black for 'x'
                    pixels[col_idx, row_idx] = (0, 0, 0)
                    for i in range(cell_size):
                        for j in range(cell_size):
                            pixels[col_idx * cell_size + i, row_idx * cell_size + j] = (0, 0, 0)

        # Save or show the image
        img.show()  # Opens the image in the default viewer
        img.save(f"grid_image{sec + 1}.png")  # Saves the image as a file
