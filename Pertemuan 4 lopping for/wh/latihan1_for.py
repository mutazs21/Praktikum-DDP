#cetak angka 1 s/d 10
print("CETAK ANGKA 1 S/D 10")
angka = 10
for no in range(angka):
    no += 1
    print("angka :", no)
    
#cetak angka Genap 1 s/d 10
print("\nCETAK ANGKA GENAP 1 S/D 10")
bil = 10
for b in range(bil):
    b += 1
    if b % 2 == 0:
        print("bil genap :", b)