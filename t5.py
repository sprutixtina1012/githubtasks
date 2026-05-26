# 5. Remove Duplicates Without Built-in Functions

text = input("Enter elements without spaces: ")
result = ""

for ch in text:
    found = False

    for r in result:
        if ch == r:
            found = True
            break

    if not found:
        result += ch

print("After removing duplicates:", result)