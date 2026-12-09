input="[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"
navodila = [x[1:-1] for x in input.split()]
print(navodila)
#[9] [*9] [/2] [1->9] [oct] [bksp]
cifra = "0"
sz = []
"""for i in navodila:
    if "*" in i:
        cifra = str(int(cifra)*int(i[1]))

    elif "/" in i:
        cifra = str(int(cifra)/int(i[1]))

    elif ">" in i:
        cifra = cifra.replace(i[0],i[3])

    elif "oct" in i:
        cifra = str(oct(int(cifra))[2:])
    elif "bksp" in i:
        cifra = cifra[:-1]
    
    else:
        cifra += i[0]
sz.append(int(cifra))
print(sz)
"""
#za 3
for zunanji in range(len(navodila)):
    for srednji in range(len(navodila)):
        for j in range(len(navodila)):
            navodila2 = [navodila[j],navodila[srednji],navodila[zunanji]]
            for i in navodila2:
                if i[0] == "*":
                    cifra = str(int(cifra)*int(i[1]))

                elif i[0] == "/":
                    cifra = str(int(int(cifra)/int(i[1])))

                elif ">" in i:
                    cifra = cifra.replace(i[0],i[3])

                elif "oct" in i:
                    cifra = str(oct(int(cifra))[2:])
                elif "bksp" in i:
                    if len(cifra) != 1:
                        cifra = cifra[:-1]
                    else:
                        cifra = "0"
                
                else:
                    if cifra == "0":
                        cifra = i[0]
                    else:
                        cifra += i[0]

            if int(cifra) != 0:
                sz.append(int(cifra))
            cifra = "0"
print(set(sz))
print(sum(set(sz)))
