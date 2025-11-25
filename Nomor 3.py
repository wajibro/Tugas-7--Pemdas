file_str = input('File yang akan dibuka: ')
find_line_str = input('Baris ke(integer): ')

try:
  input_file = open(file_str)
  find_line_int = int(find_line_str)
  line_count_int = 1
  for line_str in input_file:
    if line_count_int == find_line_int:
      print('Baris {} dari file {} berisi {}'.format(find_line_int, file_str, line_str))
      break
    else:
      print('Baris {} dari file {} berisi {}'.format(find_line_int, file_str, line_str))
    line_count_int += 1
    input_file.close()
except FileNotFoundError:
  print('Nama file - {}, tidak ditemukan'.format(file_str))
except ValueError:
  print('Baris ke - {}, bukan angka baris yang valid')

print('Program berakhir')