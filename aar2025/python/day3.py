file = open('day3.txt', 'r')
lines = file.readlines()
joltage = []

for line in lines:
    line = line.strip()
    int_list = [int(i) for i in line]
    max_num = max(int_list)
    index_of_max = int_list.index(max_num)
    if (index_of_max == len(line) - 1):
        # fjern største (og siste) tall, finn max på nytt
        int_list_temp = int_list.copy()
        int_list_temp.pop()
        max_num = max(int_list_temp)
        index_of_max = int_list_temp.index(max_num)
    # finn nest største tall
    int_list_2 = int_list[index_of_max + 1:]
    max_num_2 = max(int_list_2)
    joltage.append(int(str(max_num) + str(max_num_2)))

    print(int_list, joltage)

print(sum(joltage))
