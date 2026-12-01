from collections import Counter

with open("input.txt") as f:
    raw_input = f.read().strip()
sz = [line.strip() for line in raw_input.splitlines()]
sz2 = [x[0] for x in Counter(sz).most_common(3)]
print(int(sz2[0])* int(sz2[1])* int(sz2[2]))

sz3 = Counter(sz)
sz4 = dict(sorted(sz3.items(), key = lambda x: (int(x[1]),int(x[0]))))
sz5 = [x for x in sz4]
print(int(sz5[0])* int(sz5[1])* int(sz5[2]))

    