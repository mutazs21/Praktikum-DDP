#Variable
pelanggan = "Mahmed"
totalbelanja = 12000

# If else
'''
if totalbelanja > 100000:
    ket = "Selamat kamu datat hadiah"
else:
    ket = "Terima kasih telah berbelanja di tempat kami"
'''    

# Keterangam
ket = "Mendapatkan hadiah" if totalbelanja > 100000 else "Terima kasih telah berbelanja di tempat kami"

# Cetak data
print(pelanggan, "Total belanja anda : RP.",totalbelanja, ket)
    