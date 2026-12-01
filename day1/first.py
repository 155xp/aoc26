with open("input.txt", "r") as f:
    results = {}

    for line in f:
        clean_line = str(line.strip())

        if results.get(line) != None:
            results[line] = results[line] + 1
        else:
            results[line] = 1



three = sorted(results, key=results.get, reverse=True)[:3]
total = 1
for nums in three:
    total *= int(nums)

print(total)


