document = open('day5.txt', 'r')
lines = document.read()

data = lines.split('\n\n')

rules = data[0].split('\n')
updates = data[1].split('\n')

middle_page_list = []
sum_middle_page = 0
uncorrect_updates = []

for update in updates:
    go_to_next_update = False
    update = [int(u) for u in update.split(',')]
    while not go_to_next_update:
        for i in range(len(update)):
            page = update[i]
            prev_pages = update[:i]
            pages_after = update[i+1:]
            for rule in rules:
                X, Y = map(int, rule.split('|'))
                if page == X and Y in prev_pages: #sjekk om Y kommer før X
                    uncorrect_updates.append(update)
                    go_to_next_update = True
                    break
                if page == Y and X in pages_after: #sjekk om X kommer etter Y
                    uncorrect_updates.append(update)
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

# part 2
middle_page_list = []
sum_middle_page = 0

for update in uncorrect_updates:
    for i in range(len(update)):
        check_modified_update = True
        while check_modified_update:
            page = update[i]
            prev_pages = update[:i]
            pages_after = update[i + 1:]
            for rule in rules:
                X, Y = map(int, rule.split('|'))
                if Y == page and X in pages_after and len(pages_after) != 0:
                    ind_X = len(prev_pages) + 1 + pages_after.index(X)
                    # change order
                    update.insert(i, update.pop(ind_X)) #put X before Y
                    # exit rule-loop, check modified update
                    break
            else:
                # hvis alt OK, gå ut av while-løkken, til neste i element
                check_modified_update = False
                break
    # etter å ha gått gjennom alle i rekka
    middle_page = update[int((len(update)-1)/2)]
    middle_page_list.append(middle_page)
    sum_middle_page += int(middle_page)


print(sum_middle_page)
#6142