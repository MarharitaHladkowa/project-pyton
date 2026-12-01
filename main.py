numbers = [12, 7, 7, 3, 18, 3, 18, 10]
unique_high = []
numbers_total = sum(numbers) / len(numbers)
for top in numbers:
   if numbers.count (top)== 1 and top> numbers_total:
    unique_high.append(top)
   
print (unique_high, numbers_total)