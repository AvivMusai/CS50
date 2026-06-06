due=50



while True:
    coin= input(f"Amount Due: {due}\nInsert Coin: ")
    match coin:

       case "25":
          due=due-25

       case "10":
          due=due-10

       case "5":
          due=due-5
       case _:
          continue



    if due<=0:
       break




print("Change Owed:", due*(-1))













