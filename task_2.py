# TODO Найдите количество книг, которое можно разместить на дискете
# Параметры задачи
disk_capacity_mb = 1.44  # Объем дискеты в Мб
pages_per_book = 100     # Количество страниц в книге
lines_per_page = 50      # Число строк на странице
chars_per_line = 25      # Количество символов в строке
bytes_per_char = 4       # Байт на символ

# Вычисляем объем одной книги в байтах
chars_per_page = lines_per_page * chars_per_line  # Символов на странице
total_chars_per_book = chars_per_page * pages_per_book  # Всего символов в книге
book_size_bytes = total_chars_per_book * bytes_per_char  # Размер книги в байтах

# Конвертируем объем дискеты из Мб в байты
# 1 Мб = 1024 Кб, 1 Кб = 1024 байт
disk_capacity_bytes = disk_capacity_mb * 1024 * 1024

# Вычисляем количество книг, которое поместится на дискету
books_on_disk = int(disk_capacity_bytes // book_size_bytes)  # Целочисленное деление
print("Количество книг, помещающихся на дискету:", books_on_disk)
