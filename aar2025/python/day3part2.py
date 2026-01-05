file = open('day3.txt', 'r')
lines = file.readlines()
joltage_list = []

for line in lines:
    line = line.strip()
    int_list = [int(i) for i in line]
    joltage = []
    for i in range(12):
        max_num = max(int_list)
        index_of_max = int_list.index(max_num)
        int_list_temp = int_list.copy()
        while index_of_max > len(int_list) - (
                12 - i):  # må minst ha plass til x tall til, avh av hvor mange tall som mangler
            # fjern max num
            int_list_temp.pop(index_of_max)
            # finn max på nytt
            max_num = max(int_list_temp)
            index_of_max = int_list_temp.index(max_num)
        joltage.append(str(max_num))
        int_list = int_list[index_of_max + 1:]
    joltage_list.append(joltage)
    print(joltage)

result = []

for j in joltage_list:
    result.append(int("".join(j)))

print(sum(result))
