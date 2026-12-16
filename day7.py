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

with open("inputDay7.txt", "r") as file:
    input = [vrstica.strip() for vrstica in file]


najdeno = {}
stevilke = [1,2,3,4,5,6,7,8,9]
korak = 1
korakLen = -1;

while "X" not in najdeno and len(najdeno) > korakLen:
    korakLen = len(najdeno)
    
    for stavek in input:
        if "at" in stavek:
            if not trenutno[0] in najdeno:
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
                
            elif trenutno[0] in najdeno:
                x = int(najdeno[trenutno[0]][0]) - int(trenutno[1])
                y = int(najdeno[trenutno[0]][1]) - int(trenutno[2])
                najdeno[trenutno[-1]] = [x,y]
                print("   ", trenutno[-1], " od ", trenutno[0]) #, " => ", [x,y])
                
        else:
            trenutno = ",".join(stavek.split(" is between "))
            trenutno = ",".join(trenutno.split(" and "))
            trenutno = trenutno.split(",")
            
            if trenutno[1] in najdeno and trenutno[2] in najdeno:
                x = (int(najdeno[trenutno[1]][0]) + int(najdeno[trenutno[2]][0]))/2
                y = (int(najdeno[trenutno[1]][1]) + int(najdeno[trenutno[2]][1]))/2
                najdeno[trenutno[0]] = [x,y]

            elif trenutno[0] in najdeno and trenutno[1] in najdeno:
                x0 = int(najdeno[trenutno[0]][0])
                y0 = int(najdeno[trenutno[0]][1])
                x1 = int(najdeno[trenutno[1]][0])
                y1 = int(najdeno[trenutno[1]][1])
                x2 = x0 + (x0 - x1)
                y2 = y0 + (y0 - y1)
                najdeno[trenutno[2]] = [x2,y2]
                print("   ", trenutno[2], " pred ", trenutno[0], " in ", trenutno[1]) #, " => ", [x2,y2])
                            
            elif trenutno[0] in najdeno and trenutno[2] in najdeno:
                x0 = int(najdeno[trenutno[0]][0])
                y0 = int(najdeno[trenutno[0]][1])
                x2 = int(najdeno[trenutno[2]][0])
                y2 = int(najdeno[trenutno[2]][1])
                x1 = x0 - (x2 - x0)
                y1 = y0 - (y2 - y0)
                najdeno[trenutno[1]] = [x1,y1]
                print("   ", trenutno[1], " za ", trenutno[0], " in ", trenutno[2]) #, " => ", [x1,y1])
                
    print("korak ", korak, " count: ", korakLen, " => ", len(najdeno))
    korak += 1


if "X" in najdeno:
    print(najdeno["X"])
else:
    print("ni najdeno")


"""
X is -62,-298 from DFKC

RBRW is -62,-298 from DFKC

GN is between RBRW and GRM
GN is between GRM and CGCSW

GRM ????

CGCSW is -185,+321 from RBRC
"""

#Nevem kako pricakujejo da najdes X ce je podan between CPFV njegova lokacija ni definirana





