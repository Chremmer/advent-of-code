maxIds = list()
minIds = list()
ids = dict()

with open("input/day1.txt", "r", encoding="utf-8") as file:    
    for line in file:
        num = int(line.strip())
        ids[num] = ids.get(num, 0) + 1
        if not maxIds.__contains__(num):
            if len(maxIds) < 3:
                maxIds.append(num)
            else:
                remove = 0
                for max in maxIds:
                    if ids[num] > ids[max]:
                        remove = max
                        break
                if not remove == 0:
                    maxIds.remove(remove)
                    maxIds.append(num)
        # if not minIds.__contains__(num):
        #             if len(minIds) < 3:
        #                 minIds.append(num)
        #             else:
        #                 remove = 0
        #                 for min in minIds:
        #                     if ids[num] < ids[min]:
        #                         remove = min
        #                         break
        #                 if not remove == 0:
        #                     minIds.remove(remove)
        #                     minIds.append(num)

total = 1
for num in maxIds:
    total *= num

print("part 1: " + str(total))

minIds = list()
for key, value in ids.items():
    if len(minIds) < 3:
        minIds.append(key)
    else:
        switch = False
        for num in minIds:
            if ids[key] < ids[num]:
                switch = True
                break

        if switch:
            remove = 0
            for num in minIds:
                if remove == 0:
                    remove = num
                else:
                    if ids[num] > ids[remove]:
                        remove = num

            minIds.remove(remove)
            minIds.append(key)

total = 1
for num in minIds:
    print("min id: " + str(num))
    total *= num

print("part 2: " + str(total))

print("-----------")
for key, value in ids.items():
    print(str(key) + "- \t" + str(value))