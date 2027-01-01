ERROR_MESSAGE_MAIN = "Invalid selection, try again."

def count_words(text):
    text_list = text.split()
    return len(text_list)

def count_characters(text):
    return len(text)

def count_vowels(text):
    count = 0
    text = text.lower()
    vowels_list = ['a', 'e', 'i', 'o', 'u']
    for letter in text:
        if letter in vowels_list:
            count += 1
    return count

def count_sentences(sentence):
    count = 0
    period, exclamation, question = '.', '!', '?'
    for char in sentence:
        if char == period or char == exclamation or char == question:
            count += 1
    return count

def text_analyzer_menu():
    print('===== TEXT ANALYZER =====')
    print('1. Count words')
    print('2. Count characters')
    print('3. Count vowels')
    print('4. Count sentences')
    print('5. Complete text analysis')
    print('6. Return to main menu')

def text_analyzer():
    while True:
        text_analyzer_menu()
        choice = input("Enter your choice: ")
        if choice == '1':
            text = input("Enter your text: ")
            result = count_words(text)
            print("Word count:", result, "\n")
        elif choice == '2':
            text = input("Enter your text: ")
            result = count_characters(text)
            print("Character count:", result, "\n")
        elif choice == '3':
            text = input("Enter your text: ")
            result = count_vowels(text)
            print("Vowel count:", result, "\n")
        elif choice == '4':
            text = input("Enter your text: ")
            result = count_sentences(text)
            print("Sentence count:", result, "\n")
        elif choice == '5':
            text = input("Enter your text: ")
            word_count = count_words(text)
            character_count = count_characters(text)
            vowel_count = count_vowels(text)
            sentence_count = count_sentences(text)
            print("Word count:", word_count, "\nCharacter count:", character_count, "\nVowel count:", vowel_count, "\nSentence count:", sentence_count, "\n")
        elif choice == '6':
            print("Returning to main menu...", "\n")
            break
        else:
            print(ERROR_MESSAGE_MAIN, "\n")

if __name__ == "__main__":
    text_analyzer()