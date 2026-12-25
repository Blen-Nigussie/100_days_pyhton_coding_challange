sentence = "What is the Airspeed Velocity of an unladen Swallow?"
sentence_split = sentence.split()
# print(sentence_split)

#TODO create a new dictionary that shows the number of letters in each word

result = {word:len(word) for word in sentence_split}

print(result) 