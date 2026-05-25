# Program perhitungan matematika dasar

print('\nSelamat datang di program hitung matematika dasar!\n')
import os
def hitung_kecepatan():
    print('Hitung Kecepatan Ready!')
    jarak = float(input('Masukkan jarak (dalam meter): '))
    waktu = float(input('Masukkan waktu (dalam sekon): '))
    kecepatan = jarak / waktu
    print('Kecepatan adalah: ', kecepatan, 'm/s\n')

def hitung_luas_segitiga():
    print('Hitung Luas Segitiga Ready!')
    alas = float(input('Masukkan alas segitiga (dalam meter): '))
    tinggi = float(input('Masukkan tinggi segitiga (dalam meter): '))
    luas = 1/2 * alas * tinggi
    print ('Luas segitiga adalah: ', luas, 'm^2\n')

def hitung_luas_balok():
    print('Hitung Luas Balok Ready!')
    panjang = float(input('Masukkan panjang balok (dalam meter): '))
    lebar = float(input('Masukkan lebar balok (dalam meter): '))
    tinggi = float(input('Masukkan tinggi balok (dalam meter): '))
    luas = 2 * (panjang * lebar + panjang * tinggi + lebar * tinggi)
    print('Luas balok adalah: ', luas, 'm^2\n')

def hitung_luas_bola():
    print('Hitung Luas Bola Ready!')
    jari_jari = float(input('Masukkan jari-jari bola (dalam meter): '))
    luas = 4 * 3.14 * jari_jari ** 2
    print('Luas bola adalah: ', luas, 'm^2\n')
    
while True:
    userInput = int(input('Pilih rumus yang ingin digunakan\n\n1. Hitung Kecepatan\n2. Hitung Luas Segitiga\n3. Hitung Luas Balok\n4. Hitung Luas Bola\n\nRumus yang ingin digunakan: '))
    if userInput == 1:
        hitung_kecepatan()
    if userInput == 2:
        hitung_luas_segitiga()
    if userInput == 3:
        hitung_luas_balok()
    if userInput == 4:
        hitung_luas_bola()
    
    lanjut = input('Apakah Anda ingin menghitung lagi? (y/n): ')
    if lanjut.lower() != 'y':
        print('Terima kasih telah menggunakan program ini. Sampai jumpa!')
        break


