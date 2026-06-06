import sys
import pyfiglet
from pyfiglet import Figlet

import random

figlet = Figlet()
fonts = figlet.getFonts()

# case 1: no arguement, random font
if len(sys.argv) == 1:
    user_input = input("Input: ")
    random_number = random.randint(0, len(fonts)) # generate a randon number in the range of the fonts
    random_font = fonts[random_number] # select a random front
    figlet.setFont(font=random_font) # set the select font
    print(figlet.renderText(user_input))

elif len(sys.argv) == 3:
    if sys.argv[1] not in ["-f", "--font"] or sys.argv[2] not in fonts:
        sys.exit("Invalid usage")
    else:
        user_input = input("Input: ")
        font = sys.argv[2]
        figlet.setFont(font=font) # set the select font
        print(figlet.renderText(user_input))

else:
    sys.exit("Invalid usage")







'''
str=input("Input: ")
figlet = Figlet()
fonts = figlet.getFonts()



if len(sys.argv)==2:
    sys.exit()


elif len(sys.argv)==1:
    random_font = random.choice(fonts)
    result = pyfiglet.figlet_format(str, font=random_font)
    print("Output:\n",result)


elif len(sys.argv)==3 and sys.argv[1]=="-f":
    font1=sys.argv[2]
    if font1 in fonts:
        result = pyfiglet.figlet_format(str, font=sys.argv[2])
        print("Output:\n",result)
    else:
        sys.exit("Invalid usage")



elif len(sys.argv)==3 and sys.argv[1]=="--font":
    font1=sys.argv[2]
    if font1 in fonts:
        result = pyfiglet.figlet_format(str, font=sys.argv[2])
        print("Output:\n",result)
    else:
        sys.exit("Invalid usage")




else:
    sys.exit()

'''
