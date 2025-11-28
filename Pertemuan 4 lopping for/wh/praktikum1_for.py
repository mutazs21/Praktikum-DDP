print("MENGHITUNG TOTAL BELANJA")
jumlah_barang = int(input("Masukkan jumlah barang yang dibeli: "))
total_belanja = 0

for i in range(1, jumlah_barang + 1):
    harga = int(input(f"masukkan harga barang ke-{i}: "))
    total_belanja += harga
    
print(f"Total belanjaan Anda adalah: Rp {total_belanja}")