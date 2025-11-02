import numpy as np

document = open('06_input.txt', 'r')
lines = document.readlines()

time = lines[0].split()[1:]
distance = lines[1].split()[1:]

timee = ''
distancee = ''

for i in range(len(time)):
	timee = timee + time[i]
	distancee = distancee + distance[i]

timee = int(timee)
distancee = int(distancee)

print(timee, distancee)

count = 0

speedArray = np.arange(0,timee+1,1)
distanceArray = speedArray*(timee - speedArray)

print(speedArray, distanceArray)

vals_greater_than_record = (distanceArray > distancee).sum()

print(vals_greater_than_record)
#34278221

