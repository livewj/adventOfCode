import numpy as np

document = open('day13.txt', 'r')
lines = document.read()
patterns = lines.split("\n\n")


def find_smudge(pattern):
    for j in range(len(pattern)-1):
        print('j', j)
        line1 = pattern[j]
        line2 = pattern[j+1]

        if line1 == line2:
            line1limit = j
            line2limit = len(pattern) - 1 - (j + 1)
            limit = min(line1limit, line2limit)
            #check if one of the remaining pairs has 1 smudge
            smudges = []
            for x in range(1, limit + 1):
                templine1 = pattern[j - x]
                templine2 = pattern[j + 1 + x]
                smudge = 0
                if templine1 != templine2:
                    #count smudges
                    for i in range(len(templine1)):
                        if templine1[i] != templine2[i]:
                            smudge += 1
                smudges.append(smudge)

            #check if only one smudge in only one pair
            if len(smudges) != 0 and max(smudges) == 1 and smudges.count(1) == 1:
                print('valid')
                print("Perfect reflection found on row ", j)
                return j + 1
        else:
            #check if only 1 smudge between line1 and line2
            smudges = 0
            for i in range(len(line1)):
                if line1[i] != line2[i]:
                    smudges += 1
            if smudges == 1:
                #check if rest of pairs are equal
                line1limit = j
                line2limit = len(pattern) - 1 - (j + 1)
                limit = min(line1limit, line2limit)
                for x in range(1, limit + 1):
                    templine1 = pattern[j - x]
                    templine2 = pattern[j + 1 + x]
                    if templine1 != templine2: #pair is not equal
                        break # break inner for-loop, go to next j value
                else: # if for-loop (x) does NOT break (all lines are reflections)
                    #print('# of rows above line of reflection:', j + 1)
                    print("Smudge found on row ", j)
                    return j + 1
    return 0

#for each pattern
count = 0
for i in range(len(patterns)):
    print("Pattern: ", i)
    pattern = patterns[i].split()

    print("row-wise:")
    r = find_smudge(pattern)
    print('r =', r)
    if r == 0:
        print('column-wise:')
        patternList = [list(line) for line in pattern]
        patternT = np.array(patternList).T.tolist()
        for i in range(len(patternT)):
            patternT[i] = ''.join(patternT[i])
        c = find_smudge(patternT)
        print('c =', c)
        count += c
    count += r*100

print(count)

#22906