#Task: File Manipulation

import string

def count_words(filename):
    word_count = {}

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.lower().translate(str.maketrans("", "", string.punctuation))
                words = line.split()

                for word in words:
                    word_count[word] = word_count.get(word, 0) + 1

        print("Word counts (alphabetical order):")
        for word in sorted(word_count):
            print(f"{word}: {word_count[word]}")

    except FileNotFoundError:
        print("File not found. Please check the filename.")


filename = input("Enter the filename: ")
count_words(filename)