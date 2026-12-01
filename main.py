numbers = [1, 4, 4, 6, 8, 8, 10]
new_list = []
numbers_total = sum(numbers) / len(numbers)
for index in numbers:
    if numbers.count (index)== 1 and index> numbers_total:
       new_list.append(index)
   
print (new_list, numbers_total)