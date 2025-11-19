# # # import re
# # #Q1.Find all words starting with s,p or r and ends at 'at
# s="sat mat pat cat rat bat"
# import re
# m= re.findall(r"[spr]at", s)
# print(m)
# #
# # # #Q2.Find all words starting with except s,p or r and ends at 'at'
# s="sat mat pat cat rat bat"
# m= re.findall(r"[^spr]at", s)
# print(m)
# # #
# # #Q3.Find all 3,4 and 5 digit numbers from the string
# s="123 6738 34556 355666 76767564 445222"
# m=re.findall(r"\b\d{3,5}\b",s)
# print(m)
#
# # # #
# # # #Q4.Find all 3,4 and 5 letter words from the string
#
# s="The quick brown fox jumps over the lazy dog"
# m=re.findall(r"\b[a-z]{3,5}\b",s)
# print(m)
# # #Q5.Write a program to find filenames with particular extension
#
# s="s.html,k.txt,m.jpeg,l.py,a.jpeg"
# import re
#
# m=re.findall(r"[a-z]+.py",s)
# print(m)
# #
# # #Q6.Write a program to find words containing 'z' from a string
# # import re
# # s="abcdz abzcd zabcd hjklj"
# import re
#
# s="abcdz abzcd zabcd hjklj"
# m=re.findall(r'[a-z]z[a-z]', s)
# print(m)
#
#
# # #Q7.Check whether the given string contains only lowercase, uppercase,digits and underscore
# import re
# s="57767 dsfgdhfjv 4567%%^$%%"
# m=re.search(r'^\w+$', s) #^-starting of a string $-end of a string
# if m:
#     print(m.group())
# else:
#     print("no match")
#
# #Q8.Write a program to extract year/month/date from a url
# s="www.washingtonpost.com/news/football-insider/wp/2016/09/02"
# import re
# s="www.washingtonpost.com/news/football-insider/wp/2016/09/02"
# m=re.search(r'(\d{4})/(\d{2})/(\d{2})', s)
# if m:
#     print(m.group())
# else:
#     print("no match")

#Q9.Replace \n with space
# s="""Keep the blue flag
# flying high
# # Chelsea"""
#output:Keep the blue flag flying high Chelsea

import re
# s = """Keep the blue flag
# flying high
# Chelsea"""
# m=re.sub(r'\n', ' ', s)
# print(m)

# #Q10.Replace dot,comma and space  with :
# s="Python is a,Programming language."
# output:"Python:is:a:Programming:language:"

# import re
# s="Python is a,Programming language."
# m=re.sub(r'[., ]', ':', s)
# print(m)

#Q11.Remove all alphanumeric characters from the string
# s="adfsgdhvj5678 &#%%^&& sfdhfhj _RfGGGG"
# #output:" &#%%^&&  _"
# import re
# s="adfsgdhvj5678 &#%%^&& sfdhfhj _RfGGGG"
# m=re.sub(r'[A-Za-z0-9]', '', s)
# print(m)


#Q12.Find all words starting with vowel and ends with vowel from the given string
 # s="red green orange"
# import re
# s="red green orange"
# m=re.findall(r'[aeiouAEIOU][a-z]+[AEIOUaeiou]',s)
# print(m)

# #Q13.Find the count of numbers in the string
# s="One 1 two 2 three 3 four 4456787"
# import re
# m = re.findall(r'\d+', s)
# print("Count",len(m))