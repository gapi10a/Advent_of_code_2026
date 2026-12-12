"""with open("day4-1.txt", "r") as file:
  barcode = [line.strip() for line in file]

odgovor = 0
for koda in barcode:
  dolzina = len(koda)
  for i in range(1, dolzina + 1):
    ujemanje = True

    for r in range(1, i + 1):
      prva = None
      for j in range(r - 1, dolzina, i):
        if koda[j] != "?":
          if prva is None:
            prva = koda[j]
          elif koda[j] != prva:
            ujemanje = False
            break
      if not ujemanje:
        break

    if ujemanje:
      odgovor += i
      break

print(odgovor)"""

with open("day4-1.txt", "r") as file:

  koda = "".join(line.strip() for line in file)
odgovor = 0

dolzina = len(koda)
for i in range(1, dolzina + 1):
  ujemanje = True

  for r in range(1, i + 1):
    prva = None
    for j in range(r - 1, dolzina, i):
      if koda[j] != "?":
        if prva is None:
          prva = koda[j]
        elif koda[j] != prva:
          ujemanje = False
          break
    if not ujemanje:
      break

  if ujemanje:
    odgovor += i
    break

print(odgovor)
