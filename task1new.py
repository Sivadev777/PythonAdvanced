# Write a program to create a dictionary of vowels from a string and count their frequency
def count_vowels(s):
    vowels = 'aeiou'
    s = s.lower()
    return dict((vowel, s.count(vowel)) for vowel in vowels)


f=open("p.txt","r")
s = f.read()
vowel_freq = count_vowels(s)
print("Vowel frequency:")
print(vowel_freq)

