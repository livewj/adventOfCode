from itertools import groupby
import re

document = open('07_input.txt', 'r')
lines = document.readlines() 

numberOfHands = len(lines)

rank = ['J', '2', '3', '4', '5', '6', '7', '8', '9', 'T', 'Q', 'K', 'A']

typeDict = {
	'Five of a kind': 7,
	'Four of a kind': 6,
	'Full house': 5,
	'Three of a kind': 4,
	'Two pair': 3,
	'One pair': 2,
	'High card': 1
}

handAndType = []

def sortHands(a, b):
	hand1 = a[3]
	hand2 = b[3]
	if rank.index(hand1[0]) == rank.index(hand2[0]):
		if rank.index(hand1[1]) == rank.index(hand2[1]):
			if rank.index(hand1[2]) == rank.index(hand2[2]):
				if rank.index(hand1[3]) == rank.index(hand2[3]):
					if rank.index(hand1[4]) < rank.index(hand2[4]):
						return -1
					else:
						return 1
				if rank.index(hand1[3]) < rank.index(hand2[3]):
					return -1
				else:
					return 1
			if rank.index(hand1[2]) < rank.index(hand2[2]):
				return -1
			else:
				return 1
		if rank.index(hand1[1]) < rank.index(hand2[1]):
			return -1
		else:
			return 1
	if rank.index(hand1[0]) < rank.index(hand2[0]):
		return -1
	else:
		return 1


def sortCards(a, b):
	if rank.index(a) == rank.index(b):
		return 0
	if  rank.index(a) < rank.index(b):
		return -1
	else:
		return 1

for line in lines:
	values = line.split()
	hand = values[0]
	bid = int(values[1])

	originalHand = values[0] # not modified

	#sort hand
	numbers = []
	letters = []
	for sub in hand:
		if sub.isdigit():
			numbers.append(sub)
		else:
			letters.append(sub)
	sortedHand = sorted(letters) + sorted(numbers)

	#stringify sorted hand
	string = ''
	for element in sortedHand:
		string += element 

	#group equal characters
	grouped = [''.join(g) for _, g in groupby(string)]
	#print(grouped)


	#replace J's
	import functools
	numberOfJs = len(re.findall(r'J', hand))

	if numberOfJs == 1:
		if len(grouped) == 5: #make one pair
			v = sorted(hand, key=functools.cmp_to_key(sortCards))
			if v[-1] == "J": # replace with next highest
				hand = hand.replace("J", v[-2])
			else:
				hand = hand.replace("J", v[-1])
		if len(grouped) == 4: # make 3 of a kind
			for g in grouped:
				if len(g) == 2:
					hand = hand.replace("J", g[0])
					break
		if len(grouped) == 3:
			labels = ''
			lengths = [len(g) for g in grouped]
			if 3 in lengths:  # make 4 of a kind
				for g in grouped:
					if len(g) == 3:
						hand = hand.replace("J", g[0])
			else:
				for g in grouped:
					if len(g) == 2: # make full house
							labels = labels + g[0]
				v = sorted(labels, key=functools.cmp_to_key(sortCards))
				hand = hand.replace("J", v[-1])
		if len(grouped) == 2: #make 5 of a kind
			for g in grouped:
				if len(g) == 4:
					hand = hand.replace("J", g[0])


	if numberOfJs == 2:
		if len(grouped) == 4: # make 3 of a kind
			labels = ''
			for g in grouped:
				if len(g) == 1:
					labels = labels + g[0]
			v = sorted(labels, key=functools.cmp_to_key(sortCards))
			hand = hand.replace("J", v[-1])
		if len(grouped) == 3: # make 4 of a kind
			for g in grouped:
					if len(g) == 2 and g[0] != "J":
						hand = hand.replace("J", g[0])
		if len(grouped) == 2: # make 5 of a kind
			for g in grouped:
				if len(g) == 3:
					hand = hand.replace("J", g[0])

	if numberOfJs == 3:
		if len(grouped) == 3: # make 4 of a kind
			labels = ''
			for g in grouped:
					if len(g) == 1:
						labels = labels + g[0]
			v = sorted(labels, key=functools.cmp_to_key(sortCards))
			hand = hand.replace("J", v[-1])
		if len(grouped) == 2: # make 5 of a kind
			for g in grouped:
				if len(g) == 2:
					hand = hand.replace("J", g[0])


	if numberOfJs == 4: #make 5 of a kind
		for g in grouped:
			if len(g) == 1:
				hand = hand.replace("J", g[0])

	if numberOfJs == 5:
		hand = hand.replace("J", "A")

	#sort hand again
	numbers = []
	letters = []
	for sub in hand:
		if sub.isdigit():
			numbers.append(sub)
		else:
			letters.append(sub)
	sortedHand = sorted(letters) + sorted(numbers)

	#stringify sorted hand
	string = ''
	for element in sortedHand:
		string += element 

	#regroup equal characters after J's are replaced
	grouped = [''.join(g) for _, g in groupby(string)]

	#find type
	handType = []
	if len(grouped) == 5:
		handType = list(typeDict.keys())[6] #high card
	if len(grouped) == 4:
		handType = list(typeDict.keys())[5] # one pair
	if len(grouped) == 3:
		for g in grouped:
			if len(g) == 2:
				handType = list(typeDict.keys())[4] # two pair
				break
			if len(g) == 3:
				handType = list(typeDict.keys())[3] # three of a kind
	if len(grouped) == 2:
		for g in grouped:
			if len(g) == 2 or len(g) == 3:
				handType = list(typeDict.keys())[2] # full house
				break
			if len(g) == 4:
				handType = list(typeDict.keys())[1] # four of a kind
	if len(grouped) == 1:
		handType = list(typeDict.keys())[0] # five of a kind

	handAndType.append([hand, bid, handType, originalHand])


#group hands with same type
highcards = []
onepair = []
twopair = []
threeofakind = []
fullhouse = []
fourofakind = []
fiveofakind = []

for element in handAndType:
	typee = element[2]
	if typee == 'High card':
		highcards.append(element)
	if typee == 'One pair':
		onepair.append(element)
	if typee == 'Two pair':
		twopair.append(element)
	if typee == 'Three of a kind':
		threeofakind.append(element)
	if typee == 'Full house':
		fullhouse.append(element)
	if typee == 'Four of a kind':
		fourofakind.append(element)
	if typee == 'Five of a kind':
		fiveofakind.append(element)


#sort hands of same type
import functools

highcardssorted = sorted(highcards, key=functools.cmp_to_key(sortHands))
onepairsorted = sorted(onepair, key=functools.cmp_to_key(sortHands))
twopairsorted = sorted(twopair, key=functools.cmp_to_key(sortHands))
threeofakindsorted = sorted(threeofakind, key=functools.cmp_to_key(sortHands))
fullhousesorted = sorted(fullhouse, key=functools.cmp_to_key(sortHands))
fourofakindsorted = sorted(fourofakind, key=functools.cmp_to_key(sortHands))
fiveofakindsorted = sorted(fiveofakind, key=functools.cmp_to_key(sortHands))


#merge into one list
allHandssorted = highcardssorted + onepairsorted + twopairsorted + threeofakindsorted + fullhousesorted + fourofakindsorted + fiveofakindsorted
print(allHandssorted)

for element in allHandssorted:
	modified = element[0]
	if "J" in modified:
		print(modified)

count = 0
for i, element in enumerate(allHandssorted):
	bid = element[1]
	rank = i + 1
	product = bid*rank
	count += product


total_winnings = count
print(total_winnings)

#255632664 fasit