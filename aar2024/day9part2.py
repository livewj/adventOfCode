import copy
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

def find_leftmost_free_space(lst):
    for i in range(len(lst)):
        if lst[i] == '.':
            idx_free_space = i
            break
    return idx_free_space

def find_last_digit(lst):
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

def move_files(lst, dictionary, original_dictionary):
    for i in range(len(dictionary)):
        # find righmost file
        id = len(dictionary) - 1 - i
        filesize = dictionary[id][0]
        file_ind_start = sum([original_dictionary[i][0] + original_dictionary[i][1] for i in range(id)])
        file_ind_end = file_ind_start + dictionary[id][0]
        # find leftmost span of free space with size >= size_of_file
        for j in range(id):
            free_space_size = dictionary[j][1]
            # Stopp loopen når idx file < idx free space...
            if free_space_size >= filesize:
                # find index start/end of free space
                # Compare original dict with modified
                # sjekk om antall free spaces har endret seg i relevant dict element
                # if not equal, add differansen mellom tallene (orig - modified) for å finne riktig free space index start
                diff = 0
                if original_dictionary[j][1] != dictionary[j][1]:
                    diff = original_dictionary[j][1] - dictionary[j][1]
                free_space_ind_start = sum([original_dictionary[i][0] + original_dictionary[i][1] for i in range(j)]) + original_dictionary[j][0] + diff # TODO
                free_space_ind_end = free_space_ind_start + free_space_size
                # check if idx free space end < idx file start
                if free_space_ind_end < file_ind_start:
                    # move file to pos (update individual blocks)
                    for k in range(free_space_ind_start, free_space_ind_start + filesize):
                        lst[k] = id
                    # replace old file position with '.'
                    for l in range(file_ind_start, file_ind_end):
                        lst[l] = '.'
                    # update dictionary
                    # update free space
                    dictionary[j][1] = free_space_size - filesize
                    # go to next file id
                    break
    return lst


dictionary = convert_line_to_dict(disk_map)
original_dictionary = copy.deepcopy(dictionary)
individual_blocks = create_individual_blocks(dictionary)
individual_blocks_sorted = move_files(individual_blocks, dictionary, original_dictionary)
checksum = 0
for i in range(len(individual_blocks_sorted)):
    if individual_blocks_sorted[i] != '.':
        checksum += i*int(individual_blocks_sorted[i])

# checksum_list = [i*int(block) for i, block in enumerate(individual_blocks_sorted) if block != '.']
# checksum = sum(checksum_list)
print(checksum)
#6335973512055 too high
