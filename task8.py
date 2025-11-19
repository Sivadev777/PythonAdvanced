#wap to remove consecutive duplicate characters from the string
s="aaabbbccc"
#result-->abc
l = []
for i in s:
    if i not in l:
        l.append(i)
    else:
        continue
for i in l:
      print(i, end=" ")
