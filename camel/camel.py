str= input("camelCase: ")
for letter in str:
    if letter.isupper():
        str= str.replace(letter, "_"+(letter.lower()))
print("snake_case:",str)
