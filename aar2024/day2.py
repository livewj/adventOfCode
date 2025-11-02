data = open('day2.txt', 'r')
lines = data.readlines()


total_reports = len(lines)
unsafe_reports = 0
for line in lines:
    increasing = True
    decreasing = True
    unsafe = False
    report = line.split()
    for i in range(len(report) - 1):
        prev = int(report[i])
        current = int(report[i + 1])
        if (prev < current) & increasing:
            increasing = True
            decreasing = False
            if abs(prev - current) > 3 or prev == current:
                unsafe_reports += 1
                unsafe = True
            if unsafe:
                break
            else:
                continue
        if (prev > current) & decreasing:
            decreasing = True
            increasing = False
            if abs(prev - current) > 3 or prev == current:
                unsafe_reports += 1
                unsafe = True
            if unsafe:
                break
            else:
                continue
        else:
            unsafe_reports += 1
            break

safe_reports = total_reports - unsafe_reports
print(safe_reports)