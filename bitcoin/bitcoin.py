import sys
import requests




def main():

    if len(sys.argv)!= 2:  # sys.argv[0]- file sys.argv[1]- argumen (exist & float )
        sys.exit("Missing command-line argument")
    try: # check if the argument can be converted to float
        usd = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    price = btc_price() # call to the function
    if price is None: #
        sys.exit("Could not retrieve Bitcoin price")
    total = usd * price
    print(f"${total:,.4f}")

def btc_price():
    try:

        #requests.get(5a0469cc06b4a70542d1e1380b1302812f9c210675a331f18c308c44c4419486)
        # my key - c99a6a733bbf6550b7d7d0a4b4088344728eeb21542bbe66c9d7a20b05b254e5
        response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=c99a6a733bbf6550b7d7d0a4b4088344728eeb21542bbe66c9d7a20b05b254e5", timeout=10)
        response.raise_for_status()
        data = float(response.json()["data"]["priceUsd"])
        # USD price per 1 BTC as a float
        return data
    except (requests.RequestException, KeyError, ValueError):
        return None

if __name__ == "__main__":
    main()




'''












import sys
import requests
import json


def main():
   # url = f"https://api.coincap.io{asset_id}"

    if len(sys.argv) == 1:
        sys.exit("Missing command-line argument")
    else:
        try:
            x= float(sys.argv[1])
        except ValueError:
            sys.exit("Command-line argument is not a number")














if __name__ == "__main__":
    main()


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





        #requests.get(5a0469cc06b4a70542d1e1380b1302812f9c210675a331f18c308c44c4419486)
        # my key - c99a6a733bbf6550b7d7d0a4b4088344728eeb21542bbe66c9d7a20b05b254e5




'''
