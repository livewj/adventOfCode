document = open('day5.txt', 'r')
lines = document.read()

data = lines.split('\n\n')

rules = data[0].split('\n')
updates = data[1].split('\n')

middle_page_list = []
sum_middle_page = 0

#Bruke while her også?
for update in updates:
    update = update.split(',')
    correct = True
    for i in range(len(update)):
        page = update[i]
        prev_pages = update[:i]
        pages_after = update[i + 1:]
        for rule in rules:
            X = rule[0:2]
            Y = rule[3:5]
            if Y == page and X in pages_after:
                correct = False
                ind_X = len(prev_pages) + 1 + pages_after.index(X)
                update.insert(i, update.pop(ind_X)) #put X before Y
                break

    if not correct:
        middle_page = update[int((len(update)-1)/2)]
        middle_page_list.append(middle_page)
        sum_middle_page += int(middle_page)




print(sum_middle_page)
#6254 too high
