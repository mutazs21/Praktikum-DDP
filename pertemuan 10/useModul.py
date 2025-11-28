import myModul
import myModul as hitung
from myModul import tambah,kali
from myModul import *
from myModul import tambah as t, kali as x, pangkat as p

print('-------cara1 menggunakan modul-------')

myModul.bagi(4,2)
myModul.tambah(3,4)

print('-------cara2 dengan alias-------')

hitung.kali(3,4)
hitung.pangkat(2,3)

print('-------cara3 memanggil sebagian fungsi-------')

tambah(2,4)
kali(2,5)

print('-------cara4 memanggil semua fungsi-------')

pangkat(5,2)
kurang(20,12)
bagi(10,2)
tambah(5,4)
kali(4,5)

print('-------cara5 mengaliaskan nama fungsi')
t(2,5)
x(5,5)
p(5,3)