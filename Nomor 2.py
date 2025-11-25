path_in = 'assets/english_words.txt'
path_out = 'output/compound_words.txt'
majemuk = []

try:
  file_in = open(path_in, 'r')
  x = file_in.readlines()
  file_in.close()
except:
  print('File tidak ditemukan :(')

for i in range(len(x)):
  x[i] = x[i].replace('\n', '')

setX = set(x)

for i in x:
  for j in range(1, len(i)):
    kata1, kata2 = i[:j], i[j:]
    if kata1 in setX and kata2 in setX:
      majemuk.append('{} = {} + {}'.format(i, kata1, kata2))
      break

try:
  file_out = open(path_out, 'w')
  for i in majemuk:
    print(i, file = file_out)
except:
  print('Gagal membuat file baru :(')