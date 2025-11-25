path_in = 'assets/news.txt'
path_out = 'output/new_news.txt'

try:
  file_in = open(path_in, 'r')
  x = file_in.read().title()
except:
  print('File tidak ditemukan :(')
file_in.close()

try:
  file_out = open(path_out, 'w')
  print(x, file=file_out)
except:
  print('Gagal membuat file baru :(')
file_out.close()