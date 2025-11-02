document = open('day9.txt', 'r')
disk_map = document.readline()

# split into file & free-space pairs
# dict = { file-ID: [filesize, free-space] }
def convert_line_to_dict(line):
    dictionary = {}
    for i in range(0, len(line) - 1, 2):
        dictionary[int(i/2)] = [int(line[i]), int(line[i+1])]

    # add last number if len(line) is odd-number
    if len(line) % 2 != 0:
        id = len(dictionary)
        dictionary[id] = [int(line[-1]), 0]
    return dictionary

# convert disk map to individual blocks
def create_individual_blocks(dict):
    individual_blocks = []
    for i in range(len(dict)):
        data = dict[i]
        id = i
        file_size = data[0]
        free_space = data[1]
        file_id_list = [str(id) for _ in range(file_size)]
        free_space_list = ['.' for _ in range(free_space)]
        individual_blocks = individual_blocks + file_id_list + free_space_list
    return individual_blocks

def find_leftmost_free_space(lst): # TODO use regex findfirst
    for i in range(len(lst)):
        if lst[i] == '.':
            idx_free_space = i
            break
    return idx_free_space

def find_last_digit(lst): #TODO regex
    for i in range(len(lst)):
        if lst[len(lst) - 1 - i].isnumeric():
            last_block = lst[len(lst) - 1 - i]
            idx_last_block = len(lst) - 1 - i
            break
    return last_block, idx_last_block

# move last block (skip .) to leftmost free space block
# do so until idx_last_block = idx_free_space - 1
def sort(lst):
    unsorted = True
    while unsorted:
        idx_free_space = find_leftmost_free_space(lst)
        last_block, idx_last_block = find_last_digit(lst)
        if idx_last_block == idx_free_space - 1:
            break
        # move block
        lst[idx_free_space] = last_block
        lst[idx_last_block] = '.'
    return lst



dictionary = convert_line_to_dict(disk_map)
individual_blocks = create_individual_blocks(dictionary)
individual_blocks_sorted = sort(individual_blocks)
individual_blocks_trimmed = [item for item in individual_blocks_sorted if item != '.'] #TODO
checksum_list = [i*int(block) for i, block in enumerate(individual_blocks_trimmed)]
checksum = sum(checksum_list)
print(checksum)
#6310675819476