document = open('06_input.txt', 'r')
lines = document.readlines()

time = lines[0].split()[1:]
distance = lines[1].split()[1:]
races = len(time)

for i in range(len(time)):
	time[i] = int(time[i])
	distance[i] = int(distance[i])

print(time, distance)
product = 1
for i in range(races):
	count = 0
	print('race', i)
	for mseconds in range(time[i]+1):
		print('milliseconds:', mseconds)
		speed = mseconds 
		print('speed:', speed, 'mm/ms')
		secondsLeft = time[i] - mseconds
		myDistance = speed*(secondsLeft)
		print('my distance:', myDistance)
		if (myDistance > distance[i]):
			count += 1
		print('-')
	print('number of ways:', count)
	product *= count
	print('product:', product)