# Membuat list dua dimensi untuk menyimpan mata kuliah
mataKuliah = [
    ["Matematika", "Fisika", "Kimia", "Biologi", "Sejarah"],
    ["Bahasa Indonesia", "Bahasa Inggris", "Seni Budaya", "Pendidikan Jasmani", "Ekonomi"],
    ["Geografi", "Sosiologi", "Antropologi", "Psikologi", "Filsafat"]
    ]

print("Mata Kuliah Semester 1:", mataKuliah)

for mk in mataKuliah:
    for nama_mk in mk:
        print("Mata Kuliah:", nama_mk)