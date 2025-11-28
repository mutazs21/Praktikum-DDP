nilai = {'Firda':89, 'Inaya':100, 'Deden':59,'fawwaz':95}
print("Data Nilai : ",nilai)

print("\n-----cetak valuenya saja-------")
for skor in nilai.values():
    print("Nilai : ",skor)
    
print("\n-----cetak key/indexnya saja-------")
for nama in nilai.keys():
    print("Nama Siswa : ", nama)

print("\n------------cetak key dan values------------------\n")
for nama,skor in nilai.items():
    print("Nama Siswa : %s \t Nilai : %i" % (nama,skor))
    
