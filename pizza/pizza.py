import sys
import csv
import tabulate


if len(sys.argv)==1:
    sys.exit("Too few command-line arguments")

if len(sys.argv)>2:
    sys.exit("Too many command-line arguments")

if not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")


menu=[]

try:
    with open(sys.argv[1],"r") as file:
        reader= csv.DictReader(file) ## calls dictionary reader with the file
        for row in reader:
            menu.append(row)


except FileNotFoundError:
    sys.exit("File does not exist")


print(tabulate.tabulate(menu, headers="keys", tablefmt="grid"))


