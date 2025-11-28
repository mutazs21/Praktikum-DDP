a = 5
s = a - 1
for i in range(a):
    for j in range(i):
        print(" ", end="")

    s -= 1
    for j in range(a - i):
        print("* ", end="")
    print("") 