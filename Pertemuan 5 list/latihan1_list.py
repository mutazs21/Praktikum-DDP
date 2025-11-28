buah2an = ["Pepaya", "Mangga", "Pisang", "Jambu", "Apel", "Jeruk", "Nanas", "Salak"]

buah2an[2] = "Durian"
print(buah2an[2])

del buah2an[6]
print(buah2an[6])

buah2an.append("Rambutan")
buah2an.insert(1, "Semangka")
print(buah2an)

for buah in buah2an:
    print("buah",buah)
    
print("potong list", buah2an[1:5])