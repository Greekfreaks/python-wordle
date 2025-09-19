import random

#replace array with .txt file
word_array = ["hello", "abcde", "house", "phone"]

today_word = word_array[random.randint(0, len(word_array) -1 )]

user_guess = ''
while user_guess != today_word:     #continue loop until guess equals word
    user_guess = input("Enter a 5 letter word: ")

    for position, letter in enumerate(user_guess):
        #check if current letter matches the position, or if it is in the word.
        if letter == today_word[position]:
            print("✅", end=' ')
        elif letter in today_word:
            print("🧡", end=' ')
        else:
            print('❌', end=' ')

    print('')   #carriage return

print("You got it right: YES  SIR")