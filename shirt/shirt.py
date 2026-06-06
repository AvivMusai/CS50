import sys
from os.path import splitext
from PIL import Image, ImageOps


######## Preview to main- what we'll do#######
## 1. Take care of the argument and valid inputs.
## 2. Open image
## 3. open shirt
## 4. Get the size of the shirt
## 5. Resize muppet image to fit shirt
## 6. paste shirt in muppet
## 7. create output image


def main():
    #1
    x=check_command_line_arg()
    #2
    try:
        imagefile= Image.open(sys.argv[1])
    except FileNotFoundError:
        sys.exit("Input does not exist")
    #3
    shirtfile=Image.open("shirt.png")
    #4
    size = shirtfile.size
    #5
    muppet= ImageOps.fit(imagefile,size)
    #6
    muppet.paste(shirtfile,shirtfile)
    muppet.save(sys.argv[2])







######## Preview to the function check_command_line_arg() ""########
##  1. Check how many elements in the command-line
##  2. Check if it is a Image file
##  3. Check if extension of both files are the same


###
def check_command_line_arg():
    #1
    if len(sys.argv)<3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv)>3:
        sys.exit("Too many command-line arguments")
    #2
    file1= splitext(sys.argv[1].lower())
    file2= splitext(sys.argv[2].lower())

    if check_extension(file1[1])==False:
        sys.exit("Invalid output")
    if check_extension(file2[1])==False:
        sys.exit("Invalid output")
    #3
    if file1[1]!= file2[1]:
        sys.exit("Input and output have different extensions")


def check_extension(file): #2
    if file in [".jpg", ".jpeg", ".png"]:
        return True
    return False


if __name__ == "__main__":
    main()



