print("SELAMAT DATANG DI PERHITUNGAN MOL")
print("Sebelum kamu menghitung mol hitung dulu Massa molekul relati nya dulu(MR)")
angka1 = input("masukan jumlah atom relatif yang pertama: ")
angka2 = input("masukan jumlah atom relatif yang kedua: ")
angka3 = input("masukan jumlah atom relatif yang ketiga: ")
total = int(angka1) + int(angka2) +int(angka3)
print("jumlah MR kamu adalah " + str(total)  + "gr/n")

print("karena kamu sudah memilik nilai MR nya sebesar " + str(total) + " sekarang ayo kita hitung Mol dari senyawa tersebut!!!!")

gram = input("masukkan jumlah gram: ")
massa_molekul = input("Masukan MR nya yang telah di hitung: ")
mol = int(gram) / int(massa_molekul)
print("jumlah mol nya adalah " + str(mol))

print("TERIMA KASIHHH")