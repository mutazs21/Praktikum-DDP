pembeli = 'Mahmed'
produk = 'AC'
jumlah = 3

# Menentukan harga satuan
if produk == "TV":
    harsat = 3000000
elif produk == "Kulkas":
    harsat = 4000000
elif produk == "AC":
    harsat = 5000000
    
bruto = harsat * jumlah #harga kotor

# Menentukan Diskon
if produk == "AC" and jumlah >= 2:
    diskon = 0.2 * bruto
elif produk == 'Kulkas' and jumlah >= 2:
    diskon = 0.1 * bruto
else:
    diskon = 0.05 * bruto
    
ppn = 0.1 * (bruto - diskon)
netto = (bruto - diskon) + ppn #harga bersih

#cetak
print(
    'Nama Pembeli\t:',pembeli,
    '\nProduk\t\t:',produk,
    '\nJumlah Produk\t:',jumlah,
    '\nHarga Satuan\t:',harsat,
    '\nHarga Kotor\t:',bruto,
    '\nDiskon\t\t:',diskon,
    '\nPPN\t\t:',ppn,
    '\nJumlah Bayar\t:',netto
)
