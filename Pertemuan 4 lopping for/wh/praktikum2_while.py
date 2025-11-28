pw = "python123"
percobaan = 1

while percobaan <= 3:
    password = input("Masukkan password: ")
    if password == pw:
        print("Login Berhasil")
        break
    else:
        print("Password Salah, silakan coba lagi.\n")
        percobaan += 1
if percobaan > 3:
    print("Maaf, Anda telah melakukan 3 kali percobaan yang salah. Silakan coba lagi nanti.")
        
