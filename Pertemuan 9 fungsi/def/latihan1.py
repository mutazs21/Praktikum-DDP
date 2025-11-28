def panggilAku(nama, kota="beijing"):
    print("Panggil Aku!")
    print(f"Namaku {nama}!")
    print(f"Aku tinggal di {kota}")
    
def hitunganUmur(tahun):
    panggilAku("EL")
    tahun_sekarang = int(input("Masukan tahun sekarang:"))
    umur = tahun_sekarang - tahun
    print(f"Umurku {umur} tahun")

#panggilAku("Mamed", "Sinchuan")
#panggilAku("Aldo")
hitunganUmur(2007)