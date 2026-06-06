
n= input("What the answer to the Great Question of Life, the Universe and Everything? ")

if n.replace(" ", "")=="42":
    print("Yes")
elif n.casefold()=="forty-two":
    print("Yes")
elif n.casefold()=="forty two":
    print("Yes")
else:
    print("No")






