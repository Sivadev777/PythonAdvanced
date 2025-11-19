# Check whether two strings are anagram or not without using builtin function

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
d1 = {}
d2 = {}
for i in s1:
    if i not in d1:
        d1[i] = 1
    else:
        d1[i] = d1[i] + 1

for i in s2:
    if i not in d2:
        d2[i] = 1
    else:
        d2[i] = d2[i] + 1

if d1 == d2:
    print("Anagram")
else:
    print("Not Anagram")