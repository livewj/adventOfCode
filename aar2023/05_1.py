document = open('05_input.txt', 'r')
lines = document.read()

splitta = lines.split("\n\n")
initialSeeds = splitta[0][7:].split()
for i in range(len(initialSeeds)):
	initialSeeds[i] = int(initialSeeds[i])

print('ininital seeds:', initialSeeds)

seed = []
soil = []
fertilizer = []
water = []
light = []
temperature = []
humidity = []
location = []

seedToSoilMap = splitta[1].split('\n')
soilToFertilizerMap = splitta[2].split('\n')
fertilizerToWaterMap = splitta[3].split('\n')
waterToLightMap = splitta[4].split('\n')
lightToTemperatureMap = splitta[5].split('\n')
temperatureToHumidityMap = splitta[6].split('\n')
humidityToLocationMap = splitta[7].split('\n')

for line in seedToSoilMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)): #konverter til int
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		seed.append(numbers[1] + i)
		soil.append(numbers[0] + i)
initialSoil = []
for value in initialSeeds:
	if value in seed: #finn indeks i frømappinglista
		ind = seed.index(value)
		initialSoil.append(soil[ind])
	else:
		initialSoil.append(value)
print('initial soil:', initialSoil)


soil = [] #reset soil, ny mapping
for line in soilToFertilizerMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)):
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		soil.append(numbers[1] + i)
		fertilizer.append(numbers[0] + i)
#finn fertilizer
initialFertilizer = []
for value in initialSoil:
	if value in soil:
		ind = soil.index(value)
		initialFertilizer.append(fertilizer[ind])
	else:
		initialFertilizer.append(value)
print('initial fertilizer:', initialFertilizer)


fertilizer = [] #reset
for line in fertilizerToWaterMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)):
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		fertilizer.append(numbers[1] + i)
		water.append(numbers[0] + i)
#finn water
initialWater = []
for value in initialFertilizer:
	if value in fertilizer:
		ind = fertilizer.index(value)
		initialWater.append(water[ind])
	else:
		initialWater.append(value)
print('initial water:', initialWater)

water = [] #reset
for line in waterToLightMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)):
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		water.append(numbers[1] + i)
		light.append(numbers[0] + i)
initialLight = []
for value in initialWater:
	if value in water:
		ind = water.index(value)
		initialLight.append(light[ind])
	else:
		initialLight.append(value)
print('initial light:', initialLight)


light = [] #reset
for line in lightToTemperatureMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)):
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		light.append(numbers[1] + i)
		temperature.append(numbers[0] + i)
initialTemp = []
for value in initialLight:
	if value in light:
		ind = light.index(value)
		initialTemp.append(temperature[ind])
	else:
		initialTemp.append(value)
print('initial temp:', initialTemp)

temperature = [] #reset
for line in temperatureToHumidityMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)):
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		temperature.append(numbers[1] + i)
		humidity.append(numbers[0] + i)
initialHumidity = []
for value in initialTemp:
	if value in temperature:
		ind = temperature.index(value)
		initialHumidity.append(humidity[ind])
	else:
		initialHumidity.append(value)
print('initial humidity:', initialHumidity)


humidity = [] #reset
for line in humidityToLocationMap[1:]:
	numbers = line.split()
	for i in range(len(numbers)):
		numbers[i] = int(numbers[i])
	for i in range(numbers[2]):
		humidity.append(numbers[1] + i)
		location.append(numbers[0] + i)
initialLocation = []
for value in initialHumidity:
	if value in humidity:
		ind = humidity.index(value)
		initialLocation.append(location[ind])
	else:
		initialLocation.append(value)
print('initial location:', initialLocation)

print(min(initialLocation))