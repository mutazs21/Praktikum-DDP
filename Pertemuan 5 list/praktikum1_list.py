## Praktikum 1 List ##

# Membuat list data buah
dataBuah = [
    "apel", "jeruk", "mangga", "pisang", "semangka"
    ]

print(dataBuah)

#Menambah data di belakang
dataBuah.append("durian")
print(dataBuah)

#Menambah data di posisi tertentu
dataBuah.insert(2, "anggur")
print(dataBuah)

#Menghapus data berdasarkan index
del dataBuah[3]
print(dataBuah)

#Menghapus data berdasarkan nilai
dataBuah.remove("pisang")
print(dataBuah)

#Mengambil data berdasarkan index dan menghapusnya
buah_busuk = dataBuah.pop(0)
print("buah busuk:", buah_busuk)
print(dataBuah)

#Menampilkan semua data dengan perulangan
for buah in dataBuah:
    print("buah:", buah)
