document = open('09_input.txt', 'r')
lines = document.readlines() 

def findDiff(inputList):
	output = []
	for i in range(len(inputList)-1):
		diff = inputList[i+1] - inputList[i]
		output.append(diff)
	return output

finalValue = 0

for line in lines:
	outputArray = []
	input_ = list(map(int, line.split()))[::-1] #reverse
	outputArray.append(input_)
	while True:
		output = findDiff(input_)
		outputArray.append(output)

		if all([o == 0 for o in output]):
			outputArray[-1].append(0)
			numberOfRows = len(outputArray)
			for i in range(numberOfRows-1):
				row = numberOfRows-i
				previousRow = numberOfRows-i-1
				#print(outputArray[row-1][-1], outputArray[previousRow-1][-1])
				nextValue = outputArray[row-1][-1] + outputArray[previousRow-1][-1]
				outputArray[previousRow-1].append(nextValue)
			finalValue += outputArray[0][-1]
			break
		else:
			input_ = output
			continue
		break
	print(outputArray)


print(finalValue)
# 2075724761