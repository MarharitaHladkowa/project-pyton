fh = open('test.txt', 'w+')
print("Файл открыт")

fh.write('first line\nsecond line\nthird line')
print("Текст записан")

fh.seek(0)
print("Курсор перемещён")

while True:
    line = fh.readline()
    print("Прочитано:", repr(line))

    if not line:
        break

    print(line)

fh.close()




