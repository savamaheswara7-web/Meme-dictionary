meme_dict = {
            "CRINGE": "Something exceptionally weird or embarrassing",
            "LOL": "A common response to something funny ",
    'SUS': 'A shortned work for suspicious',
            }
word = input("Type in a word you don't understand (use all capital letters!): ")
if word in meme_dict.keys():
    # What should we do if the word was found?
    print (meme_dict[word])
else:
    print ('mhhh. the word your looking for is not in here.')
    # What should we do if the word wasn't found?
