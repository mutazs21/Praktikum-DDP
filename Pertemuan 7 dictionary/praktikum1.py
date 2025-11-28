# Membuat dictianary berisi nama (key) dan nilai (value)
nilai = {
    "Firda" : 89,
    "Inaya" : 100,
    "Deden" : 59,
    "Fawwaz" : 95
}
print(nilai)

# menggunakan nilai di dictionary
nilai["Firda"] = 80
print("Data niali firda setelah diubah : ", nilai["Firda"])

# menghapus item dalam dictionary
del nilai["Inaya"]
print("Data nilai setelah Inaya dihapus : ", nilai)

# Nested Dictionary
siswa = {
    'S1': {'nama': 'Rina', 'nilai':85},
    'S2': {'nama': 'Mamed', 'nilai':90},
    'S3': {'nama': 'Jaki', 'nilai':70},
    'S4': {'nama': 'Rins', 'nilai':79},
    'S5': {'nama': 'Aji', 'nilai':100}
}

hasil = []

print("ID\tNama\t\tNilai")
for id, data in siswa.items():
    nama = data['nama']
    nilai = data['nilai']
    print(f'{id}\t{nama}\t\t{nilai}')
    
# Proses penilian dan status
for id, data in siswa.items():
    nama = data['nama']
    nilai = data['nilai']
    
    status = ('gagal', 'lulus') [nilai >=80]
    
    # menetukan grade berdasarkan nilai
    if 90 <= nilai <= 100:
        grade = 'A'
    elif 80 <= nilai < 90:
        grade = 'B'
    elif nilai >= 60 and nilai < 75: 
        grade = "C"
    elif nilai >= 30 and nilai < 60: 
        grade = "D"
    elif nilai >= 0 and nilai < 30: 
        grade = "E"
    else: 
        grade = "E"
        
    # menentukan predikat berdasarkna grade
    match grade:
        case 'A': predikat = 'Sangat Baik'
        case 'B': predikat = 'Baik'
        case 'C': predikat = 'Cukup'
        case 'D': predikat = 'Kurang'
        case 'E': predikat = 'Sangat Kurang'

    hasil.append((id, nama, nilai, status, grade, predikat))

#menampilkan hasil
print("\nHasil Evaluasi Nilai Siswa")
print("====================================================")
print("ID\tNama\tNilai\tStatus\tGrade\tPredikat")
print("====================================================")

for data in hasil:
    id, nama, nilai, status, grade, predikat = data
    print(f"{id}\t{nama}\t{nilai}\t{status}\t{grade}\t{predikat}")

