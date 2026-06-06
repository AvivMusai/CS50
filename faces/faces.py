def main():
    str=input("tell me something\n")
    convert(str)

def convert(str):
    str=str.replace(":)","🙂")
    str=str.replace(":(","🙁")
    print(str)





main()
