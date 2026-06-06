greeting= input("Greeting: ").replace(" ","")

if greeting.lower().startswith("hello"):
    print("$0",end="")
elif greeting[0].lower()=="h":
    print("$20",end="")
else:
    print("$100",end="")





