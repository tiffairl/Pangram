"""This exercise is about the use of all the letters in the English alphabet."""
import string

def is_pangram(sentence):
    alphabet = set(string.ascii_lowercase)
    letters = set(sentence.lower())
    return alphabet.issubset(letters)
