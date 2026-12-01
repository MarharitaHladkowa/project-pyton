numbers = [4, 8, 2, 10, 6]

new_list = []
numbers_total = sum(numbers) / len(numbers)
for index in numbers:
    if index > numbers_total:
       new_list.append(index)
   
print (new_list, numbers_total)