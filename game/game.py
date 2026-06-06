import random

# if not number continue loop
while True:
    level = input("Level: ")
    if level.isdecimal() and int(level) != 0:
        # create the game
        random_number = random.randint(1, int(level)) # generate a random between 1 and the input level
        #guess = input("guess: ") # get the guessed number from the user
        while True:
            guess = input("Guess: ")
            if guess.isdecimal() and int(guess) != 0: # verify to user input is a number
                  if int(guess) > random_number: # check if its to large
                        print("Too large!")
                  if int(guess) < random_number:

                      print("Too small!")
                  if int(guess) == random_number:
                       print("Just right!")
                       exit()
            else:
                 continue

    else:
        continue
