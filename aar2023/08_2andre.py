import numpy as np

document = open('08_input.txt', 'r')
lines = document.readlines() 

instructions = lines[0].split()
print(instructions)

def in_list(str,nodes):
    for i in nodes:
        if str in i[0]:
            return nodes.index(i)
    return -1


nodes = []
startNodes = []

for line in lines[2:]:
	values = line.split()
	node = values[0]
	leftElement = values[2][1:-1]
	rightElement = values[3][:-1]
	nodes.append((node, leftElement, rightElement))
	if node[2] == "A":
		startNodes.append((node, leftElement, rightElement))

#print(nodes)
steps = np.empty([len(startNodes)], dtype=int)

#find the path length of each start node
for i, node in enumerate(startNodes):
	step = 0
	currentNode = node
	#print('startnode', currentNode)
	while True:
		for instruction in instructions[0]:
			step += 1
			direction = {"L" : 1, "R" : 2}[instruction]
			nextNode = currentNode[direction]
			nextNodeInx = in_list(nextNode, nodes)
			currentNode = nodes[nextNodeInx]
			#print(currentNode)
			if currentNode[0][2] == "Z":
				steps[i] = step
				#print('steps', step)
				break
		if currentNode[0][2] == "Z":
			break	

print('steps:', steps)


#find the LCM (least commom multiplumm) of these
LCM = np.lcm.reduce(steps)
print('LCM', LCM)

#fasit 8906539031197
