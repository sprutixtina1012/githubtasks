# 4. Longest Substring Without Repeating Characters

string = input("Enter a string: ")

longest = ""
current = ""

for ch in string:
    if ch in current:
        index = current.index(ch)
        current = current[index + 1:]

    current += ch

    if len(current) > len(longest):
        longest = current

print("Longest substring:", longest)
print("Length:", len(longest))