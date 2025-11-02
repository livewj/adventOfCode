import concurrent.futures

document = open('05_input.txt', 'r')
lines = document.read()

def finnDestinationNumber(map, initiellNummer):
	destinationNumber = []
	for line in map[1:]: #for hver rad legg til map (kan være feil dersom mappingen ikke finnes i akkurat denne raden)
		numbers = line.split()
		for i in range(len(numbers)):
			numbers[i] = int(numbers[i])
		
		destinationStart = numbers[0]
		sourceStart = numbers[1]
		Range = numbers[2]
		#print(destinationStart, sourceStart, Range)

		if initiellNummer >= sourceStart and initiellNummer < sourceStart + Range:
			#finn indeks
			ind = initiellNummer - sourceStart
			destinationNumber.append(destinationStart + ind)
		else:
			destinationNumber.append(initiellNummer)

	#returner tall dersom den er en annen enn inputtallet (har en mapping)
	for tall in destinationNumber:
		if tall != initiellNummer:
			 return tall


	return destinationNumber[0]



splitta = lines.split("\n\n")
initialSeedsData = splitta[0][7:].split()
for i in range(len(initialSeedsData)):
	initialSeedsData[i] = int(initialSeedsData[i])

print('ininital seeds data:', initialSeedsData)
seedStart = initialSeedsData[0::2]
seedRange = initialSeedsData[1::2]

seedToSoilMap = splitta[1].split('\n')
soilToFertilizerMap = splitta[2].split('\n')
fertilizerToWaterMap = splitta[3].split('\n')
waterToLightMap = splitta[4].split('\n')
lightToTemperatureMap = splitta[5].split('\n')
temperatureToHumidityMap = splitta[6].split('\n')
humidityToLocationMap = splitta[7].split('\n')


def compute_location(seed_start, seed_range, index):
	seed_value = seed_start[index]
	location_val = float('inf')
	for j in range(seed_range[index]):
		seed_soil = seed_value + j
		soil = finnDestinationNumber(seedToSoilMap, seed_soil)
		fertilizer = finnDestinationNumber(soilToFertilizerMap, soil)
		water = finnDestinationNumber(fertilizerToWaterMap, fertilizer)
		light = finnDestinationNumber(waterToLightMap, water)
		temp = finnDestinationNumber(lightToTemperatureMap, light)
		humidity = finnDestinationNumber(temperatureToHumidityMap, temp)
		location = finnDestinationNumber(humidityToLocationMap, humidity)

		if location < location_val:
			location_val = location

	return location_val


location_val = 999999999999

# Use ThreadPoolExecutor for parallel processing
with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(compute_location, seedStart, seedRange, idx) for idx in range(len(seedStart))]

    # Wait for all computations to finish
    concurrent.futures.wait(futures)

    # Retrieve results
    for future in futures:
        result = future.result()
        location_val = min(location_val, result)

# Now location_val contains the minimum location value
print(location_val)
