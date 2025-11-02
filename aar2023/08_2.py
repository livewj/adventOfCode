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


print(nodes)
currentNodes = startNodes
print(currentNodes)


steps = 0
rounds = 0

while True:
	rounds += 1
	for instruction in instructions[0]:
		steps += 1
		for i, currentNode in enumerate(currentNodes): # for hver currentnode, finn neste currentnode
			direction = {"L" : 1, "R" : 2}[instruction]
			newNode = currentNode[direction]
			newNodeInx = in_list(newNode, nodes)
			currentNodes[i] = nodes[newNodeInx]
			#print(currentNodes[i])
		if all([ele[0][2] == "Z" for ele in currentNodes]): #sjekk om alle ender på Z. #hvis ikke, gå til neste instruction
			break
	else: #if the loop completes without encountering a break, it executes the else 
		continue
	break


print('rounds:', rounds)
print('steps:', steps)


#The common solution is to find the length of each individual path and then take the LCM of these
while True:
	rounds += 1
	for instruction in instructions[0]:
		print(instruction)
		if instruction == "L":
			steps += 1
			node = currentNode[1]
			newNodeInx = in_list(node, nodes)
			currentNode = nodes[newNodeInx]
			print(currentNode)
			if node == "ZZZ":
				break
		if instruction == "R":
			steps += 1
			node = currentNode[2]
			newNodeInx = in_list(node, nodes)
			currentNode = nodes[newNodeInx]
			print(currentNode)
			if node == "ZZZ":
				break
	if currentNode[0] == "ZZZ":
		break