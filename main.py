numbers = [3, 7, 7, 2, 9, 5]
new_list = []
numbers_total = sum(numbers) / len(numbers)
for index in numbers:
    if numbers.count (index)== 1 and index> numbers_total:
       new_list.append(index)
   
print (new_list, numbers_total)