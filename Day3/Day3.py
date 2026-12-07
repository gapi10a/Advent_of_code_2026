
sz = []

with open("day3_input.txt", "r") as file:
    for line in file:
        sz.append(list(line.strip()))

sz2 = []
vrsta = {}

for index, value in enumerate(sz):
    vrsta[index] = 0
    for index_rov, value_row in enumerate(value):
        if value_row == "#":
            sz2.append([index,index_rov])
            vrsta[index] += 1

ponovitve = [x for x in vrsta.values()]
print(ponovitve)
print(sz2)

kvadrati = 0

for i in range(len(sz2)):
    for j in range(i+1, len(sz2)):
        if sz2[i][0] == sz2[j][0]:
            x = sz2[j][1] - sz2[i][1]
            y = sz2[i][0] + x
            if [y, sz2[i][1]] in sz2 and [y, sz2[j][1]] in sz2:
                kvadrati += 1
                print([sz2[i][0], sz2[i][1]])

print(kvadrati)
