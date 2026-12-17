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

file_name = "inputDay7.txt"
#file_name = "inputDay7-small-test.txt"

with open(file_name, "r") as file:
    input = [vrstica.strip() for vrstica in file]


najdeno = {}
between_dict1 = {}
between_dict2 = {}
stevilke = [1,2,3,4,5,6,7,8,9]
korak = 1
korakLen = -1;

while "X" not in najdeno and len(najdeno) > korakLen:
    korakLen = len(najdeno)
    
    for stavek in input:
        if "at" in stavek:
            # if not trenutno[0] in najdeno:
            trenutno = stavek.split(" is at ")
            x, y = trenutno[1].split(",")
            najdeno[trenutno[0]] = [int(x), int(y)]

        elif "from" in stavek:
            trenutno = ",".join(stavek.split(" is "))
            trenutno = ",".join(trenutno.split(" from "))
            trenutno = trenutno.split(",")
            
            if trenutno[-1] in najdeno:
                x = najdeno[trenutno[-1]][0] + int(trenutno[1])
                y = najdeno[trenutno[-1]][1] + int(trenutno[2])
                najdeno[trenutno[0]] = [x,y]

            elif trenutno[0] in najdeno:
                x = najdeno[trenutno[0]][0] - int(trenutno[1])
                y = najdeno[trenutno[0]][1] - int(trenutno[2])
                najdeno[trenutno[-1]] = [x,y]
                print("   ", trenutno[-1], " od ", trenutno[0]) #, " => ", [x,y])
                
        else:
            trenutno = ",".join(stavek.split(" is between "))
            trenutno = ",".join(trenutno.split(" and "))
            trenutno = trenutno.split(",")

            # b is between a and c
            b = trenutno[0] 
            a = trenutno[1]
            c = trenutno[2]
            
            if a in najdeno and c in najdeno:
                x = (najdeno[a][0] + najdeno[c][0]) / 2
                y = (najdeno[a][1] + najdeno[c][1]) / 2
                najdeno[b] = [x,y]

            elif a in najdeno and b in najdeno:
                x0 = najdeno[a][0]
                y0 = najdeno[a][1]
                x1 = najdeno[b][0]
                y1 = najdeno[b][1]
                x2 = (x1 + (x1 - x0))
                y2 = (y1 + (y1 - y0))

                if x1 != (x0 + x2) / 2 or y1 != (y0 + y2) / 2:
                    print("ERROR")

                najdeno[c] = [x2,y2]
                print("   ", c, " za ", a, " in ", b) #, " => ", [x2,y2])
                            
            elif b in najdeno and c in najdeno:
                x1 = najdeno[b][0]
                y1 = najdeno[b][1]
                x2 = najdeno[c][0]
                y2 = najdeno[c][1]
                x0 = (x1 - (x2 - x1))
                y0 = (y1 - (y2 - y1))

                if x1 != (x0 + x2) / 2 or y1 != (y0 + y2) / 2:
                    print("ERROR")

                najdeno[a] = [x0,y0]
                print("   ", a, " pred ", b, " in ", c) #, " => ", [x1,y1])

            else:
                # Solve for:
                # GN is between RBRW and GRM
                # GN is between GRM and CGCSW
                # => RBRW = CGCSW or CGCSW = RBRW
                #
                # 1st pass:
                # store (GN,RBRW) = GRM
                # store (GN,GRM) = CGCSW
                #
                # 2nd pass:
                # d2 = [(GN,GRM)] = CGCSW
                # if CGCSW in najdeno => RBRW = CGCSW
                if (b,c) in between_dict1:
                    d2 = between_dict1[(b,c)]

                    if a in najdeno:
                        najdeno[d2] = najdeno[a]
                    elif d2 in najdeno:
                        najdeno[a] = najdeno[d2]
                else:
                    between_dict1[(b,a)] = c
                    # between_dict1[(b,c)] = a # a = between b in c => also: a = between c in b
           

                # the following code is never executed so it is commented:
                # a ... b ... c => a between a2 and c2 => c2 == b (all 4 are on one line) => a2 ... a ... b (==c2) ... c => if a2 and c are known => calculate a and b
                if a in between_dict2:
                    (a2, c2) = between_dict2[a]
                    if c2 == b and a2 in najdeno and c in najdeno:
                        # we have: a2 a(=c2) b c
                        x1 = int(najdeno[a2][0])
                        y1 = int(najdeno[a2][1])
                        dx = int(najdeno[c][0]) - x1
                        dy = int(najdeno[c][1]) - y1
                        # a and c are in line between a2 and c
                        najdeno[a] = [int(round(x1 + dx * 1/3)), int(round(y1 + dy * 1/3))]
                        najdeno[b] = [int(round(x1 + dx * 2/3)), int(round(y1 + dy * 2/3))]
                # a ... b ... c => c between a2 and c2 => a2 == b (all 4 are on one line) => a ... b (==a2) ... c ... c2 => if a and c2 are known => calculate b and c
                elif c in between_dict2:
                    (a2, c2) = between_dict2[c]
                    if a2 == b and a in najdeno and c2 in najdeno:
                        # we have: a b(=a2) c c2
                        x1 = int(najdeno[a][0])
                        y1 = int(najdeno[a][1])
                        dx = int(najdeno[c2][0]) - x1
                        dy = int(najdeno[c2][1]) - y1
                        # a and c are in line between a2 and c
                        najdeno[b] = [int(round(x1 + dx * 1/3)), int(round(y1 + dy * 1/3))]
                        najdeno[c] = [int(round(x1 + dx * 2/3)), int(round(y1 + dy * 2/3))]
            
            between_dict2[b] = (a,c)

                # print("   ", stavek)
                
    print("korak ", korak, " count: ", korakLen, " => ", len(najdeno))
    korak += 1


if "X" in najdeno:
    print("X is at ", najdeno["X"])
else:
    print("ni najdeno: resenih ", len(najdeno), " od ", len(input))

# not correct:
# 20085,18011
# 19850,17902
#
# probably correct: X = (18190, 16368)


"""
X is -62,-298 from DFKC

RBRW is -62,-298 from DFKC

GN is between RBRW and GRM
GN is between GRM and CGCSW

GRM ????

CGCSW is -185,+321 from RBRC

RBRC is +235,-153 from VGFVJ

HRH is +235,-153 from VGFVJ

HGRS is +149,+70 from HRH
DNGBR is +218,-209 from HRH

HGRS - never again

DNGBR is -15,-126 from QP

QP is between KS and PHFFW

CMQSS is +210,+46 from PHFFW
    HFVBTK is -334,-129 from CMQSS
    CMQSS is +210,+46 from PHFFW
    W is between CMQSS and CRJRFM
    ...

KS is -210,-46 from CRJRFM
    ...
"""




