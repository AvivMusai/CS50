name= input("File name: ").replace(" ","")


if name.lower().endswith(".gif"):
    print("image/gif", end=" ")

elif name.lower().endswith(".jpg"):
    print("image/jpeg", end=" ")

elif name.lower().endswith(".jpeg"):
    print("image/jpeg", end=" ")

elif name.lower().endswith(".png"):
    print("image/png", end=" ")

elif name.lower().endswith(".pdf"):
    print("application/pdf", end=" ")

elif name.lower().endswith(".txt"):
    print("text/plain", end=" ")

elif name.lower().endswith(".zip"):
    print("application/zip", end=" ")

else:
    print("application/octet-stream", end=" ")





