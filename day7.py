"""with open("inputDay7.txt", "r") as file:
    input = [vrstica.strip() for vrstica in file]

najdeno = {}
stevilke = [1,2,3,4,5,6,7,8,9]
while "SHOVEL" not in najdeno:
    for stavek in input:
        if "at" in stavek:
            trenutno = stavek.split(" is at ")
            najdeno[trenutno[0]] = trenutno[1].split(",")
        elif "from" in stavek:
            trenutno = ",".join(stavek.split(" is "))
            trenutno = ",".join(trenutno.split(" from "))
            trenutno = trenutno.split(",")
            if trenutno[-1] in najdeno:
                x = int(najdeno[trenutno[-1]][0]) + int(trenutno[1])
                y = int(najdeno[trenutno[-1]][1]) + int(trenutno[2])
                najdeno[trenutno[0]] = [x,y]
        else:
            trenutno = ",".join(stavek.split(" is between "))
            trenutno = ",".join(trenutno.split(" and "))
            trenutno = trenutno.split(",")
            if trenutno[1] in najdeno and trenutno[2] in najdeno:
                x = (int(najdeno[trenutno[1]][0]) + int(najdeno[trenutno[2]][0]))/2
                y = (int(najdeno[trenutno[1]][1]) + int(najdeno[trenutno[2]][1]))/2
                najdeno[trenutno[0]] = [x,y]

print(najdeno["SHOVEL"])"""

with open("Day7.txt", "r") as file:
    input = [vrstica.strip() for vrstica in file]


najdeno = {}
stevilke = [1,2,3,4,5,6,7,8,9]
while "X" not in najdeno:
    for stavek in input:
        if "at" in stavek:
            trenutno = stavek.split(" is at ")
            najdeno[trenutno[0]] = trenutno[1].split(",")
        elif "from" in stavek:
            trenutno = ",".join(stavek.split(" is "))
            trenutno = ",".join(trenutno.split(" from "))
            trenutno = trenutno.split(",")
            if trenutno[-1] in najdeno:
                x = int(najdeno[trenutno[-1]][0]) + int(trenutno[1])
                y = int(najdeno[trenutno[-1]][1]) + int(trenutno[2])
                najdeno[trenutno[0]] = [x,y]
        else:
            trenutno = ",".join(stavek.split(" is between "))
            trenutno = ",".join(trenutno.split(" and "))
            trenutno = trenutno.split(",")
            if trenutno[1] in najdeno and trenutno[2] in najdeno:
                x = (int(najdeno[trenutno[1]][0]) + int(najdeno[trenutno[2]][0]))/2
                y = (int(najdeno[trenutno[1]][1]) + int(najdeno[trenutno[2]][1]))/2
                najdeno[trenutno[0]] = [x,y]

print(najdeno["X"])


#Nevem kako pricakujejo da najdes X ce je podan between CPFV njegova lokacija ni definirana





