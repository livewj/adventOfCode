data = open('day2.txt', 'r')
lines = data.readlines()


total_reports = len(lines)
unsafe_reports = 0
for line in lines:
    increasing = True
    decreasing = True
    unsafe = False
    number_of_bad_levels = 0
    skip = False
    report = line.split()
    for i in range(len(report) - 1):
        prev = int(report[i])
        current = int(report[i + 1])
        if skip:
            prev = int(report[i - 1])
            skip = False
        if (prev < current) & increasing:
            increasing = True
            decreasing = False
            if abs(prev - current) > 3 or prev == current:
                if i != (len(report) - 2):
                    number_of_bad_levels += 1
                    skip = True
                if number_of_bad_levels > 1:
                    unsafe = True
                    unsafe_reports += 1
                    break #go to next report
                continue
            if unsafe:
                break
            else:
                continue
        if (prev > current) & decreasing:
            decreasing = True
            increasing = False
            if abs(prev - current) > 3 or prev == current: #aldri sann
                if i != (len(report) - 2): #plukker ikke opp dersom nest siste tall er feil >_>
                    number_of_bad_levels += 1
                    skip = True
                if number_of_bad_levels > 1:
                    unsafe = True
                    unsafe_reports += 1
                    break #go to next report
                continue
            if unsafe:
                break
            else:
                continue
        else:
            if i != (len(report) - 2): #hvis siste feiler fjernes bare den siste og OK
                number_of_bad_levels += 1 #ikke øk før du har testet fjerning av begge leveler
                skip = True
                if number_of_bad_levels > 1:
                    unsafe = True
                    unsafe_reports += 1
                    break #go to next report

safe_reports = total_reports - unsafe_reports
print(safe_reports)