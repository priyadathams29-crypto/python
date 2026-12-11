"""P33: Count vowels, words, and character frequencies in a sentence."""
from collections import Counter
sentence=input("Enter a sentence: ")
vowels=sum(ch.lower() in "aeiou" for ch in sentence)
frequencies=Counter(ch.lower() for ch in sentence if not ch.isspace())
print("Vowel count:",vowels)
print("Word count:",len(sentence.split()))
print("Character frequencies:")
for char,count in sorted(frequencies.items()): print(repr(char),count)
