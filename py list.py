# List
# List digunakan untuk menyimpan banyak data (item) di dalam satu variabel.
# Jadi daripada bikin variabel satu-satu, kita bisa ngumpulin data dalam satu wadah.

# Di Python, List adalah salah satu dari 4 tipe data bawaan untuk menyimpan koleksi data.
# Tiga lainnya adalah:
# - Tuple      -> mirip list tapi isinya tidak bisa diubah
# - Set        -> data unik, tidak berurutan
# - Dictionary -> data berbentuk pasangan key dan value
# Masing-masing punya fungsi dan keunggulan sendiri.

# List dibuat menggunakan tanda kurung siku []

listini = ["apel", "pisang", "mangga"]
print (listini)  # Output: ['apel', 'pisang', 'mangga']
# karena daftar diindeks, daftar dapat memiliki item dengan nilai yang sama:
# contoh:
thislist = ["apel", "pisang", "mangga", "apel", "kiwi"]
print(thislist)  # Output: ['apel', 'pisang', 'mangga', 'apel', 'kiwi']

# panjang list dapat diukur menggunakan fungsi len()
print(len(thislist))  # Output: 5

# item list - jenis data
list1 = ["apel", "pisang", "mangga"]          # list of strings
list2 = [1, 5, 7, 9, 3]                  # list of integers
list3 = [True, False, False]             # list of booleans
# sebuah list juga dapat berisi berbagai jenis data:
list4 = ["abc", 18, True, 40.5, "male"]
print(list4)  # Output: ['abc', 18, True, 40.5, 'male']

#======= type()
# dari perspektif tipe data, sebuah list adalah objek dari tipe 'list'
print(type(listini))  # Output: <class 'list'>

# contoh
contohlist = ["apel", "pisang", "mangga"]
print(type(contohlist))  # Output: <class 'list'>

# =====the list() constructor
thislist = list(("apel", "pisang", "mangga"))  # note the double round-brackets
print(thislist)  # Output: ['apel', 'pisang', 'mangga']

# ======Item list akses
# akses item list dengan menyebutkan indeksnya dalam tanda kurung siku []
thislist = ["apel", "pisang", "mangga"]
print(thislist[1])  # Output: pisang

# indeks dimulai dari 0, jadi indeks 1 adalah item kedua
# noted: indeks negatif (-1,-2, dll) juga bisa digunakan untuk mengakses item dari belakang
print(thislist[-1])  # Output: mangga

# =====Rentang Indeks
# Anda dapat menentukan rentang indeks dengan menentukan di mana untuk memulai dan di mana untuk akhiri jangkauan.
# Saat menentukan rentang, nilai kembalian akan menjadi daftar baru dengan item yang ditentukan.
thislist = ["apel", "pisang", "mangga", "jeruk", "kiwi", "melon", "cerry"]
print(thislist[2:5])  # Output: ['mangga', 'jeruk', 'kiwi']
# catatan: item pada indeks 5 tidak termasuk    
print(thislist[:4])  # Output: ['apel', 'pisang', 'mangga', 'jeruk']
# jika kita tidak menentukan nilai awal, maka indeks akan dimulai dari 0
print(thislist[2:])  # Output: ['mangga', 'jeruk', 'kiwi', 'melon', 'cerry']
# jika kita tidak menentukan nilai akhir, maka indeks akan berakhir pada item terakhir
print(thislist[-4:-1])  # Output: ['kiwi', 'melon', 'cerry']
# indeks negatif juga bisa digunakan dalam rentang

# =====periksa item
list5 = ["apel", "jeruk", "mangga"]
if "apel" in list5:
    print("YA!, 'apel ada di daftar buah'")

# ========UBAH NILAI ITEM=========

# untuk mengubah nilai tertentu, perhatikan no indeks
# contoh
list6 = ["apel", "pisang", "ceri"]
list6[1] = "kiwi"
print(list6)

# ubah rentang nilai Item
# Untuk mengubah nilai item dalam rentang tertentu, tentukan daftar dengan nilai baru, dan rujuk ke rentang angka indeks tempat Anda ingin menyisipkan nilai baru:

# contoh
list7 = ["apel", "pisang", "ceri","orange","kiwi","mangga"]
list7[1:3] = ["semangka", "jambu"]
print =(list7)
list7[1:3] = ["semangka"]
print = (list7)

# Masukkan Item
# Untuk memasukkan item daftar baru, tanpa mengganti nilai apa pun yang ada, kita dapat menggunakan insert() method.

# The insert() metode menyisipkan item pada indeks yang ditentukan:
# contoh
 
list8 = ["apel", "mangga","nanas"] 
list8.insert(2, "watermelon")
print(list8)

# ====MENAMBAHKAN LIST ITEMS====
# Untuk Menambahkan iterm ke akhir daftar gunakan append().
# contoh
list9 = ["apel", "pisang", "ceri"]
list9.append("jeruk")
print(list9)

#Untuk memasukan item daftar pada indeks tertentu, gunakan insert()
# contoh 
list10 = ["apel", "pisang", "ceri"]
list1o.inset(1, "jeruk")
print(list10)

# perpanjang daftar
# untuk menambahkan elemen dari daftar lain ke daftar , gunakan extend()
# contoh
list11 = ["apel", "pisang", "ceri"]
tropis = ["mangga","nanas","pepaya"]
list11.extend(tropis)
print(list11)

# Tambahkan Iterable Apapun
# extend() tidak harus Menambahkan daftar, anda dapat menambahkan objek Apapun yang dapat diulang(tupple, set,kamus,dll)
# contoh
list12 = ["apel", "pisang", "ceri"]
tupple = ("kiwi", "jeruk")
list12.extend(tupple)
print(list12)

# ====Remove/Hapus List ITem
# remove() metode untuk menghapus item yang ditentukan
# contoh
# hapus pisang
list13 = ["apel", "pisang", "ceri"]
list13.remove("pisang")
print(list13)

# jika terdapat lebih dari satu item dengan nilai yang sama , maka remove() menghilangkan yang pertama
# contoh 
list14 = ["apel", "pisang", "ceri", "pisang", "kiwi"]
list14.remove("pisang")
print(list14)

# hapus Indeks Tertentu
# pop() metode menghapus yang di tentukan indeks
# contoh
list15 = ["apel", "pisang", "ceri"]
list15.pop(1)
print(list15)
# del juga menghapus yang ditentukan indeks
# contoh
list16 = ["apel", "pisang" "ceri"]
del list16[0]
print(list16)
# bisa juga menghapus sepenuhnya
list17 = ["apel", "pisang", "ceri"]
del list17
print(list17)

# hapus daftar
# contoh
list18 = ["apel", "pisang", "ceri"]
list18.clear()
print(list18)

# ====LOOP LISt
# anda dapat mengulang item daftar dengan menggunakan for
# contoh
list19 = ["apel", "pisang", "ceri"]
for x in list19:
    print(x)

# loop melalui angka indeks
# gunakan range() dan len() berfunsi untu membuat iterable yang sesuai 
# contoh
list20 = ["apel","pisang", "ceri"]
for i in range(len(list20)):
    print(list20[i])
# iterable yang dibuat pada contoh di atas adala [0, 1, 2]
# Mengunakan while loop
# gunakan len() berfungsi untuk menentukan panjang daftar, kemudian mulai dari 0 dan loop jalan anda melalui item daftar dengan mengacu pada indeks mereka

# noted untuk meningkatkan indek sebesar 1 setelah setiap iterasi
# contoh
list21 = ["apel", "pisang", "ceri"]
i = 0
while i < len(list21):
    print(list21[i])
    i = i + 1

# looping Mengunakan Pemahaman Daftar
# contoh
list22 = ["apel", "pisang", "ceri"]
[print(x) for x in list22]

# comeprhansion/pemahaman list
# Pemahaman daftar menawarkan sintaksis yang lebih pendek ketika Anda ingin membuat daftar baru berdasarkan nilai an daftar yang ada.

# Contoh:

# Berdasarkan daftar buah-buahan, Anda menginginkan daftar baru, yang hanya berisi buah-buahan dengan huruf "a" pada namanya.

# Tanpa pemahaman daftar Anda harus menulis a for pernyataan dengan tes bersyarat di dalamnya:

buah = ["apel","pisang","ceri","kiwi","mangga"]
listbaru = []

for x in buah:
    if "a" in x:
        listbaru.append(x)
print(listbaru)

# dengan pemahaman daftar bisa cuma satu baris kode

listbaru1 = [x for x in buah if "a" in x]
print (listbaru1)

# Sintaksnya
# newlist = [expression for item in iterable if condition == True]

# kondisi adalah seperti filter yang hanya menerima item yang mengevaluasi untuk True
# contoh 
listbaru2 = [x for x in buah if x != "apel"]
print(listbaru2)

# Kondisinya [if x != "apple"]  akan kembali True untuk semua elemen lainnya daripada "apel", membuat daftar baru berisi semua buah kecuali "apel".

# kondisi bersifat opsional dan dapat dihilangkan:
# contoh
listbaru2 = [x for x in fruits]
pritn(listbaru2)

# iterable
# iterabel dapat berupa objek Apapun yang dapat di ulang, seperti daftar, tupel, set, dll/
# contoh
# anda dapat menggunakan range() fungsi untuk membuat iterable
listbaru3 = [x for x in range(10)]
print(listbaru3)

# contoh yang sama tapi dengan syarat
listbaru4 = [x for x in range(10) if x <5]

# ekspresi
#  ekspresi adalah item saat ini dalam iterasi, tetapi juga merupakan hasil, yang dapat Anda manipulasi sebelum berakhir seperti item daftar di yang baru daftar:

# contoh
listbaru5 = [x.upper() for x in buah]
print(listbaru5)

# bisa juga mengatur hasilnya untuk apapun
# contoh atur semua nilai dalam daftar baru ke halo
listbaru6 = ['halo' for x in buah]
print(listbaru6)
# ekspresi juga dapat berisi kondisi, tidak seperti filter, tetapi sebagai a cara untuk memanipulasi hasil:
listbaru7 = [x if x !="pisang" else "jeruk" for x in buah] 
print(listbaru7)
# ekspresi pada contoh di atas mengatakan:

# "Kembalikan barangnya jika bukan pisang, jika pisang kembalikan jeruk".










