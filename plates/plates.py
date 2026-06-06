def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_capitals(s,count):
    count_of_capitals=0
    for i in range(len(s)):
        if s[i].isupper():
            count_of_capitals=count_of_capitals+1

    count=count_of_capitals
    if count_of_capitals>=2:
        return True
    return False


def is_digit(s,count_digits):
    count_digits=0
    flag=0
    for i in range(len(s)):
        if (s[i].isdigit()) and (flag==0):
            first_digit_index=i
            if s[i]=='0':
                return False
            count_digits=count_digits+1
            flag=1
        elif s[i].isdigit():
            count_digits=count_digits+1
        elif flag==0:
            continue
        else:
            return False

    return True

    #if s[first_digit_index]==0:
    #    return False
    #for c in s[first_digit_index:]:
     #   if c.isupper():
    #        return False

    #return True








def is_valid(s):
    count=0
    count_digits=0
    if len(s)<2 or len(s)>6 :
        return False
    elif not is_capitals(s,count):
        return False
    elif not is_digit(s,count_digits):
        return False
    else:
        return True





main()
