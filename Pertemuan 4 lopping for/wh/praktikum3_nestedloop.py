print("TABEL PERKALIAN")
n = int(input("Masukkan angka untuk tabel perkalian: "))

for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(f"{i*j:3}", end="")
        
    print("")  # untuk ganti baris  
    
