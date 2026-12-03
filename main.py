message = "Never argue with stupid people, they will drag you down to their level and then beat you with experience."
search = "r"
result = 0
for index in message:
    if index == search:
        result += 1

print(f"The letter '{search}' appears {result} times in the message.")