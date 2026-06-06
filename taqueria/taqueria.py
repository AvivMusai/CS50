def main():
    menu= {"Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00}

    counter=0


    while True:
        try:

            item = input("Item: ")
            flag=0

            for entree in menu:
                if item.lower()== entree.lower():
                    counter=counter+ menu[entree]
                    flag=1
                    break
            if flag==1:
                print(f"${counter:.2f}")
                flag=0
            else:
                continue

        except EOFError:
            print("No input available (EOF).")
            break







main()

