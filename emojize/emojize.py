import emoji

# Get a dictionary of all emojis and their information
all_emojis_data = emoji.EMOJI_DATA

# To get a list of all the actual emoji characters
emoji_list = list(all_emojis_data.keys())

str = input("Input: ")
print("Output:",end=" ")
print(emoji.emojize(str, language='alias'))



