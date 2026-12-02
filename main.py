def modify_list(lst: list) -> list:
    lst = lst.copy()
    lst.append(4)
    return lst

my_list = [1, 2, 3]
new_list = modify_list(my_list)

print(my_list)  # [1, 2, 3] — исходный список
print(new_list) # [1, 2, 3, 4] — копия