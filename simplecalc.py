# simple calculator + - * /

def tambah(x, y):
    return x + y
def kurang(x, y):
    return x - y
def kali(x, y):
    return(x * y)
def bagi(x, y):
    return(x / y)

print("Pilih operasi matematika:\n1. Penjumlahan (+)\n2. Pengurangan (-)\n3. Perkalian (*)\n4. Pembagian (/)")


while True:
    userinput = int(input('Masukkan pilihan operasi (1/2/3/4): '))
    if userinput == 1:
        angka1 = float(input('Masukkan angka pertama: '))
        angka2 = float(input('Masukkan angka kedua: '))
        print(angka1, '+', angka2, '=', tambah(angka1, angka2))
    elif userinput == 2:
        angka1 = float(input('Masukkan angka pertama: '))
        angka2 = float(input('Masukkan angka kedua: '))
        print(angka1, '-', angka2, '=', kurang(angka1, angka2))
    elif userinput == 3:
        angka1 = float(input('Masukkan angka pertama: '))
        angka2 = float(input('Masukkan angka kedua: '))
        print(angka1, '*', angka2, '=', kali(angka1, angka2))
    elif userinput == 4:
        angka1 = float(input('Masukkan angka pertama: '))
        angka2 = float(input('Masukkan angka kedua: '))
        print(angka1, '/', angka2, '=', bagi(angka1, angka2))
    else:
        print('Input tidak valid, silakan coba lagi.')
    lanjut = input('Apakah Anda ingin menghitung lagi? (y/n): ')
    if lanjut.lower() != 'y':
        print('Terima kasih telah menggunakan program ini. Sampai jumpa!')
        break


