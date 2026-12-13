input = [
    "A is at 10606,13707",
    "B is +17,-161 from A",
    "C is -91,+60 from D",
    "E is at 10379,13888",
    "G is +0,-0 from H",
    "SHOVEL is between F and C",
    "F is at 9960,13817",
    "D is between E and B"
]
najdeno = {}

found = False
while not found:
    index = []
    ponovitev = 0
    for stavek in input:
        if "at" in stavek:
            najdeno[stavek[0]] = stavek[8:].split(",")
            index.append(ponovitev)
        elif "from" in stavek:
            if stavek[-1] in najdeno:
                zacasno = stavek[5:-7].split(",")
                najdeno[stavek[0]] = [int(najdeno[stavek[-1]][0]) + int(zacasno[0]),int(najdeno[stavek[-1]][1]) + int(zacasno[1])]
                index.append(ponovitev)
        elif "between" in stavek:
            if stavek[-1] in najdeno and stavek[-7] in najdeno:
                najdeno[stavek[0]] = [(int(najdeno[stavek[-7]][0])+int(najdeno[stavek[-1]][0]))/2,(int(najdeno[stavek[-7]][1])+int(najdeno[stavek[-1]][1]))/2]
                index.append(ponovitev)
        ponovitev +=1
    if "S" in najdeno:
        found = True
            
print(najdeno["S"])
# naredi seznam vseh obstojecih lokacij z zanko ki gre naprej cez vse stringe v seznamu in gre na zacetko dokler so velike crke in pogledas najdalso ki je nato pa namesto da gres direktno dolzino oindeksa gres doklzino tega inmena if [x for x in lokacije] in stavek[:dolzina najdalse lokacije] da ti vrne x ki je to kar trenutno isces nato pa po istem postopku se za ostale lokacije ki so podane v stavku