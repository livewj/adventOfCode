document = open('05_input.txt', 'r')
lines = document.read()

def finnDestinationNumber(map, initiellNummer):
	destinationNumber = []
	for line in map[1:]:
		numbers = line.split()
		for i in range(len(numbers)):
			numbers[i] = int(numbers[i])
		
		destinationStart = numbers[0]
		sourceStart = numbers[1]
		Range = numbers[2]
		print(destinationStart, sourceStart, Range)
		
		for value in initiellNummer:
			if value >= sourceStart and value < sourceStart + Range:
				#finn indeks
				ind = value - sourceStart
				destinationNumber.append(destinationStart + ind)
			else:
				destinationNumber.append(value)
	#fjern oppdaterte tall
	for i in range(len(initialSeeds)):
		for j in range(i, len(destinationNumber), len(initialSeeds)):
		#hvis ikke tallene er like, behold det siste tallet
			if destinationNumber[j] != initiellNummer[i]:
				destinationNumber[i] = destinationNumber[j]

	return destinationNumber[:len(initialSeeds)]



splitta = lines.split("\n\n")
initialSeeds = splitta[0][7:].split()
for i in range(len(initialSeeds)):
	initialSeeds[i] = int(initialSeeds[i])

print('ininital seeds:', initialSeeds)

seedToSoilMap = splitta[1].split('\n')
soilToFertilizerMap = splitta[2].split('\n')
fertilizerToWaterMap = splitta[3].split('\n')
waterToLightMap = splitta[4].split('\n')
lightToTemperatureMap = splitta[5].split('\n')
temperatureToHumidityMap = splitta[6].split('\n')
humidityToLocationMap = splitta[7].split('\n')


soil = finnDestinationNumber(seedToSoilMap, initialSeeds)
fertilizer = finnDestinationNumber(soilToFertilizerMap, soil)
water = finnDestinationNumber(fertilizerToWaterMap, fertilizer)
light = finnDestinationNumber(waterToLightMap, water)
temp = finnDestinationNumber(lightToTemperatureMap, light)
humidity = finnDestinationNumber(temperatureToHumidityMap, temp)
location = finnDestinationNumber(humidityToLocationMap, humidity)
print(location, min(location))
