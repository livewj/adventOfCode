import re

document = open('day5.txt', 'r')
lines = document.read()

data = lines.split('\n\n')

rules = data[0].split('\n')
updates = data[1].split('\n')

middle_page_list = []
sum_middle_page = 0

for update in updates:
    go_to_next_update = False
    update = update.split(',')
    while not go_to_next_update:
        for i in range(len(update)):
            page = update[i]
            prev_pages = update[:i]
            pages_after = update[i+1:]
            for rule in rules:
                X = rule[0:2]
                Y = rule[3:5]
                if page == X and Y in prev_pages: #sjekk om Y kommer før X
                    go_to_next_update = True
                    break
                if page == Y and X in pages_after: #sjekk om X kommer etter Y
                    go_to_next_update = True
                    break
            if go_to_next_update:
                break
        else:
            #hvis den har kommet seg gjennom alle pagene uten å exite while-løkka
            middle_page = update[int((len(update)-1)/2)]
            middle_page_list.append(middle_page)
            sum_middle_page += int(middle_page)
            go_to_next_update = True




print(sum_middle_page)
#5391