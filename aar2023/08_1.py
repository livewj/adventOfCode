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

for line in lines[2:]:
	values = line.split()
	node = values[0]
	leftElement = values[2][1:-1]
	rightElement = values[3][:-1]
	nodes.append((node, leftElement, rightElement))
	if node == "AAA":
		startNode = (node, leftElement, rightElement)

print(nodes)

currentNode = startNode
print(currentNode)
steps = 0
rounds = 0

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

print('rounds:', rounds)
print('steps:', steps)

