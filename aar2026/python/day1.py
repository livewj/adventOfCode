from typing import Counter

file = open('../resources/day1.txt', 'r')
lines = file.readlines()

def convert_strings_to_ints(strings):
    return list(map(int, strings))

def find_most_common_numbers(numbers, amount):
    return Counter(numbers).most_common(amount)

ints = convert_strings_to_ints(lines)
most_common_numbers = find_most_common_numbers(ints, len(ints))
answer_1 = most_common_numbers[0][0] * most_common_numbers[1][0] * most_common_numbers[2][0]
answer_2 = most_common_numbers[-1][0] * most_common_numbers[-2][0] * most_common_numbers[-3][0]

print(answer_2)
