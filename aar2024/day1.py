document = open('day1.txt', 'r')
lines = document.readlines()

list1 = []
list2 = []
for line in lines:
    data = line.split()
    list1.append(int(data[0]))
    list2.append(int(data[1]))

list1.sort()
list2.sort()
distance = 0

for i in range(len(list1)):
    distance += (abs(list1[i] - list2[i]))

print(distance)

## part 2
similarity_score = 0
for i in range(len(list1)):
    appearances = 0
    for j in range(len(list2)):
        if (list2[j] == list1[i]):
            appearances += 1
    similarity_score += list1[i]*appearances

print(similarity_score)
