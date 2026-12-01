numbers = [12, 7, 7, 3, 18, 3, 18, 10]
position= []
unique_high = []
numbers_total = sum(numbers) / len(numbers)
for top in numbers:
   if numbers.count (top)== 1 and top> numbers_total:
    unique_high.append(top)

   for number in unique_high:
     position.append(number)
print (unique_high, position)