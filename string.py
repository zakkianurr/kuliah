### latihan 1
# A
for ch in 'abc123XYZ':
  if ch.isupper() : # kalo ch ini karakternya upper / caps
    print (ch.lower(), end='') #print ch dalam bentuk kecil

  elif ch.islower: # kalo ch ini lower / kecil
    print (ch.upper(), end='') #print ch CAPS
    
  else :
    print (ch, end='') # print ch aja (abc123XYX)
    
# B
s1 = 'Where are the snows of yesterday' # kalimatya
s2 = s1.split() # pisahin kalimat jadi perkata --> index
print(s2[-2]) # s2 index ke-(-2) 

# C
the_list = ['Where', 'are', 'the', 'snows?'] # buat listnya
s = '*'.join(the_list) # menambahkan karakter '*' di antara tiap elemen list
print(s)

# D
s = 'It is either easy or impossible'
# ganti kata 'easy' jadi 'hard', ganti kata yg berawalan 'im' dengan '' alias kosong
s = s.replace ('easy', 'hard').replace('im', '') 
print(s)


### Latihan 2
# program yang menerapkan string dan (minimal) 2 string method
str = 'Hi, my name is Zakkia'
s1 = str.center(30) # menempatkan string di tengah dgn lebar 20
s2 = str.count('i') # menghitung karakter 'i' yg ada di dalam string
s3 = str.rindex('a') # mencari index terakhir karakter 'a' di dalam string (index perkarakter)
print(s1) 
print(s2)
print(s3)


### Latihan 3 - Program inisial nama user
name = input('Masukkan nama anda : ') # misal : ZAKKIA NUR RIZQI
name = name.split() # ubah string ke list --> ['ZAKKIA', 'NUR', 'RIZQI']
# kapital name[0] + lower semua huruf index ke-1 dst (masih dlm bentul list)
format = [name[0].capitalize()] + [n.lower() for n in name[1:]] # ['Zakkia', 'nur', 'rizqi']
name = ' '.join(format) # jadikan string lagi dengan menggabungkan spasi pd tiap elemen list
inisial = ''.join(n[0] for n in format) # mengambil index ke-0 tiap elemen format --> Znr
print(f'Inisial dari {name} adalah {inisial}')


### Latihan 4 - String angram
str1 = input('Masukkan string pertama : ') 
str2 = input('Masukkan string kedua : ')

# hapus spasi dan ubah semua input jadi lower
flag1 = str1.replace(' ','').lower() 
flag2 = str2.replace(' ','').lower()

if len(flag1) == len(flag2): # cek jumlah char kedua input, kalo jumlah sama
  if sorted(flag1) == sorted(flag2): # cek kesamaan char, kalau sama :
    print(f'{flag1} dan {flag2} merupakan anagram')
    
  else : # kalo char ada yang beda :
    print(f'{flag1} dan {flag2} bukan anagram')

else: # kalo jumlah char beda
  print(f'jumlah char {flag1} dan {flag2} beda, bukan anagram')


### Latihan 5 - Menampilkan digit 
# buat pola angka 0-9 menggunakan tuple
pola = [['###', '# #', '# #', '# #', '###'] , [' # ', '## ', ' # ', ' # ', '###'], # 0 1
    ['###', '  #', '###', '#  ', '###'], ['###', '  #', '###','  #', '###'],  # 2 3
    ['# #', '# #', '###', '  #', '  #'], ['###','#  ','###', '#  ', '###'],  # 4 5
    ['###', '#  ', '###', '# #','###'], ['###', '  #', '  #', '  #', '  #'], # 6 7
    ['###', '# #', '###', '# #', '###'], ['###', '# #', '###', '  #', '###']] # 8 9

# buat perulangan bila yang user input bukan digit
while True:
    angka = input('Masukkan digit angka yang ingin di cetak : ') 
      
    if angka.isdigit() : # bila inputnya bukan digit :
      for i in range (5) : # baris (tuple pola tadi bentuknya baris bukan kolom)
        output ='' # var kosong untuk menyimpan output
                  
        for digit in angka : # baca angka yang user input
          index = int(digit) # casting input user --> integer
          output += pola[index][i] + " "  # masukkan pola pd index ke-(angka) dalam 5 baris (i)
          print(output) # print hasil
          break # stop
        
    else: # bila input user bukan digit seluruhnya :
      print('Anda hanya boleh memasukkan input berupa angka 0-9!')
      continue # program akan mengulang dari user input angka
    break

### Latihan 6 - list of string +1
input = ['04', '10', '06'] # list of string
print(f'input = {input}')
input = ''.join(input) # gabungkan string jadi 1
input = int(input) # casting string --> integer
input += 1 # +1
input = str(input) # casting integer --> string
output = list(input) # jadikan list of string lagi
print(f'output = {output}') # tampilkan