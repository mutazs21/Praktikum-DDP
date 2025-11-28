nama = input("Siapa namamu? ")
alamat = input("Dimana rumahmu? ")
agama = input("""Apa Agamamu? Islam/Kristen/Hindu/Budha
jawabanmu = """)
jabatan = input("Apa jabatanmu? \n Manager/Asisten Manager/Supervisor/Staff \n jawabanmu = ")

def getGapok(jabatan):
    return {
        "Manager": 15000000,
        "Asisten Manager": 10000000,
        "Supervisor": 7000000,
        "Staff": 4000000
    }[jabatan]
    
tubjab = 0.3 * getGapok(jabatan)
bpjs = 0.1 * getGapok(jabatan)

status = input("Apakah anda sudah menikah? (y/n) ")

def getTunkel():
    if status == "y":
        return 0.1 * getGapok(jabatan)
    else:
        return 0
    
gator = getGapok(jabatan) + tubjab + bpjs + getTunkel()

def hitunganZalat():
    if agama == "Islam" and gator >= 7000000:
        return 0.025 * gator
    else:
        return 0

gaber = gator - hitunganZalat()

print(f""" Nama pegawai \t\t: {nama}
    Alamat pegawai \t: {alamat}
    agama pegawai \t: {agama}
    jabatan pegawai \t: {jabatan}
    Status menikah \t: {'Menikah' if status == 'y' else 'Belum Menikah'}
    gaji pokok \t\t: Rp {getGapok(jabatan)}
    tunjangan jabatan \t: Rp {tubjab}
    bpjs \t\t: Rp {bpjs}
    tunjangan keluarga \t: Rp {getTunkel()}
    gaji kotor \t\t: Rp {gator}
    zakat profesi \t: Rp {hitunganZalat()}
    gaji bersih \t: Rp {gaber}
    """)