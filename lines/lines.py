import sys

if len(sys.argv)==1:
    sys.exit("Too few command-line arguments")

if len(sys.argv)>2:
    sys.exit("Too many command-line arguments")

if not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")

counter=0

try:
    with open(sys.argv[1],"r") as file:
        lines= file.readlines()
        for line in lines:
            if line.strip()=="":
                continue
            if line.lstrip().startswith("#"):
                continue
            counter+=1
except FileNotFoundError:
    exit.sys("File does not exist")
print(counter)



