import sys
import csv


if len(sys.argv)<3:
    sys.exit("Too few command-line arguments")

if len(sys.argv)>3:
    sys.exit("Too many command-line arguments")

students=[]
try:
    ###open the file, read it and split the name value to 2: last& first. Then make each row a dictionary and put it on a list.
    with open(sys.argv[1]) as file:
        reader= csv.DictReader(file)
        for row in reader:
            last,first= row["name"].split(",")
            first= first.strip()
            last= last.strip()
            student={
                "first":first,
                "last":last,
                "house":row["house"]
            }

            students.append(student)


except FileNotFoundError:
    sys.exit(f"Could not read {sys.argv[1]}")

with open(sys.argv[2],"w",newline="") as file:
    writer=csv.DictWriter(file, fieldnames=["first", "last","house" ])
    writer.writeheader()
    for student in students:
        writer.writerow(student)














