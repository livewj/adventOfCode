from collections import defaultdict, deque

document = open('day5.txt', 'r')
lines = document.read()

data = lines.split('\n\n')

rules = data[0].split('\n')
updates = data[1].split('\n')

# Parse rules into a dependency graph
# graph = for hver X: Liste over de ulike Y-verdiene X kan ha
# indegree = for hver Y: Antall forekomster av hver Y
graph = defaultdict(list)
indegree = defaultdict(int)

# Create graph edges and indegree map
for rule in rules:
    X, Y = map(int, rule.split('|'))
    graph[X].append(Y)
    indegree[Y] += 1
    if X not in indegree:
        indegree[X] = 0

# Function to perform topological sort on a subset of numbers
def topoligical_sort(nums):
    nums_set = set(nums)
    # henter indegree (forekomster av Y) for hvert tall i nums
    in_degree = {node: indegree[node] for node in nums_set}
    # lager basically en dict med relevante regler {X: [Y1, Y2, ...]} hvor Y'ene er med i nums
    adj_list = {node: [neighbor for neighbor in graph[node] if neighbor in nums_set] for node in nums_set}

    # Queue for nodes with no incoming edges
    # liste med noder (X/pages) som IKKE har noen Y-forekomster
    queue = deque([node for node in nums if in_degree[node] == 0])
    sorted_list = []

    #while queue != tom
    while queue:
        #fjerner noden fra køen
        node = queue.popleft()
        sorted_list.append(node)
        #for hver nabo til noden
        for neighbor in adj_list[node]:
            #trekk 1 fra antall forekomster av Y
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(sorted_list) == len(nums):
        return sorted_list
    else:
        raise ValueError("Cycle detected in dependencies!")

# Sort each update list
sorted_updates = []
for update in updates:
    update_list = list(map(int, update.split(',')))
    sorted_list = topoligical_sort(update_list)
    sorted_updates.append(sorted_list)

# Compute middle_page_list and sum_middle_page
middle_page_list = []
sum_middle_page = 0
for sorted in sorted_updates:
    middle_page = sorted[len(sorted) // 2]
    middle_page_list.append(middle_page)
    sum_middle_page += middle_page

print(sum_middle_page)