import re  # Built-in regular expression module

'''
Removes space, punctuations and special characters from the phrase
'''
def create_list_of_words(phrase):
  # find spaces in the phrase
  filtered_words = re.findall("[a-zA-Z]+", phrase)  # a list of words
  return filtered_words

'''
swap first letter of third word with that of first word and making first letter capital
'''
def swap_letters(words_list):
  temp = words_list[2][0]    # saving first letter of third word
  words_list[2] = words_list[0][0] + words_list[2][1:]   # changing first letter of third word
  words_list[0] = temp.upper() + words_list[0][1:]       # changing first letter of first word
  return words_list

'''
add 69@@ before the last word
'''
def add_gibberish_before_last_word(words_list):
  last_index = len(words_list) - 1
  words_list[last_index] = '69@@' + words_list[last_index]
  return words_list

'''
add @@ at the front and back of the password
'''
def add_gibb_before_and_after_pwd(words_list):
  gibb = "@@"
  result = gibb + ''.join(words_list) + gibb
  return result

'''
generates strong memorable password based on the phrase supplied by calling above functions and returns the password and its length.
'''
def pwd_generator(phrase):
  phrase_lowercase = phrase.lower()   # makes all letters of the phrase small
  words_list = create_list_of_words(phrase_lowercase)
  words_list = swap_letters(words_list)
  words_list = add_gibberish_before_last_word(words_list)
  result = add_gibb_before_and_after_pwd(words_list)
  # ph_filtered = filter_phrase(phrase)
  # result = encrypt_phrase(ph_filtered)
  return result, len(result)



pwd, length = pwd_generator("Train, test, iterate, deploy")
print(f"Your strong password is {pwd} and its length is {length}.")