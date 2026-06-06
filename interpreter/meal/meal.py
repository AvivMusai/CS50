def main():
    str=input("What thime is it? ")
    time2=convert(str)
    #print(time2)

    if time2 >= 7 and time2 <= 8:
        print("breakfast time",end="")

    elif time2 >= 12 and time2 <= 13:
        print("lunch time",end="")

    elif time2 >= 18 and time2 <= 19:
        print("dinner time",end="")






def convert(time):
    x, y = time.split(":")
    x=int(x)
    y=int(y)
    #if x>12 :
     #   temp= x-12
      #  temp2= float(y/60)
    #else:
    temp= x
    temp2= float(y/60)

    return round(temp +temp2, 5)



if __name__ == "__main__":
    main()

