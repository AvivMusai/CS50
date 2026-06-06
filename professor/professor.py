
import random


def main():


    listOperand1 = []
    listOperand2 = []

    nLevel = get_level()

    for i in range(10):
        listOperand1.append(generate_integer(nLevel))
        listOperand2.append(generate_integer(nLevel))

    nScore = 0

    for i in range(10):
        nAttempts = 3

        while nAttempts > 0:
            try:
                nAnswer = int(input(f"{listOperand1[i]} + {listOperand2[i]} = "))
            except ValueError:
                nAttempts= nAttempts-1
                print("EEE")
                continue
            finally:
                if nAttempts == 1:
                    print(
                        f"{listOperand1[i]} + {listOperand2[i]} = {listOperand1[i]+listOperand2[i]}"
                    )
                    break
            if nAttempts == 0:
                print(
                        f"{listOperand1[i]+listOperand2[i]}"
                    )


            if nAnswer == (listOperand1[i] + listOperand2[i]):
                nScore += 1
                break
            else:
                nAttempts -= 1
                print("EEE")

    print(f"Score: {nScore}")


def get_level():
    while True:
        try:
            nLevel = int(input("Level: ").strip())

            if nLevel in [1, 2, 3]:
                return nLevel
            else:
                continue
        except ValueError:
            continue


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        raise ValueError


if __name__ == "__main__":
    main()
