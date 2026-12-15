
Seed= "ntrhmspb"
Password_start= 1383
Password_length= 16
i = 0
geslo = Seed
while len(geslo) < Password_start + Password_length:
    geslo += geslo[i:i*2+1][::-1]
    i+=1
    print(geslo)
print(geslo[Password_start-1:Password_start+Password_length-1])






