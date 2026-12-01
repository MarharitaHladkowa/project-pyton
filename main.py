numbers = [8, 3, 5, 3, 9]
new_list = []
numbers_total = sum(numbers) / len(numbers)
for index in numbers:
    if numbers.count (index)== 1 and index> numbers_total:
       new_list.append([index])
   
print (new_list, numbers_total)