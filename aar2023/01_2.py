import re

document = open('0112_input_1.txt', 'r')
lines = document.readlines() 

count = 0

number_dict = {
	"one" : 1,
	"two" : 2,
	"three" : 3,
	"four" : 4, 
	"five" : 5,
	"six" : 6,
	"seven" : 7,
	"eight" : 8,
	"nine" : 9,
}

for line in lines:
	result = []
	
	#finn ord
	for key in number_dict.keys():
		if key in line:
			indeces = [i for i in range(len(line)) if line.startswith(key, i)]
			for i in indeces:
				result.append([number_dict[key], i])

	"""
	#finn første
	pattern = re.compile('(?:one|two|three|four|five|six|seven|eight|nine|\d)')
	match = pattern.search(line)
	
	if match:
		result.append(match.group())
	
	
	#finn siste
	pattern = re.compile('(?:eno|owt|eerht|ruof|evif|xis|neves|thgie|enin|\d)')
	match = pattern.search(line[::-1])

	if match:
		result.append(match.group()[::-1])
		
		
	for idx, i in enumerate(result):
		for key in number_dict.keys():
			if i == key:
				result[idx] = number_dict[key]
	
	for idx, i in enumerate(result):
		result[idx] = int(result[idx])

	
	final_res = "{}{}".format(result[0], result[1])
	count += int(final_res)
	print(final_res, count)
"""

	#finn tall
	result_num = [[int(number.group(0)),number.start(0)] for number in re.finditer("\d", line)]

	for element in result_num:
		result.append(element)
	
	
	index = []
	for element in result:
		index.append(element[1])
	
	first = min(index)
	last = max(index)
	
	print(result)
	
	for element in result:
		if element[1] == first:
			first_num = element[0]
		if element[1] == last:
			last_num = element[0]
	
	final_res = "{}{}".format(first_num, last_num)
	count += int(final_res)
	print(final_res, count)

	