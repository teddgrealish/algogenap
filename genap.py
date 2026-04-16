def fibonacci(n):
    a, b = 1, 1
    hasil = []

    for i in range(n):
        hasil.append(a)
        a, b = b, a + b

    return hasil


while True:
    print("\nmenu pilihan")
    print("1. Barisan Fibonacci")
    print("2. M Kali N")
    print("0. Keluar")

    pilih = int(input("Pilih Menu : "))

    if pilih == 1:
        jumlah = int(input("\nMasukkan Jumlah Suku : "))
        fibo = fibonacci(jumlah)
        print("barisan fibonacci sebanyak", jumlah, "suku :")
        print(", ".join(map(str, fibo)))

    elif pilih == 2:
        bil = int(input("\nMasukkan Suatu Bilangan Bulat : "))
        pengali = int(input("Masukkan Suatu Bilangan Pengali : "))
        print(f"\n{bil} x {pengali} = {bil * pengali}")

    elif pilih == 0:
        print("Program selesai.")
        break

    else:
        print("Menu tidak valid!")