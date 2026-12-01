numbers = [12, 7, 7, 3, 18, 3, 18, 10]
new_list = []
numbers_total = sum(numbers) / len(numbers)
for top in numbers:
    if numbers.count (top)== 1 and top> numbers_total:
     new_list.append(numbers.index(top))
   
print (new_list, numbers_total)