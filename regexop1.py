#given a string
# s=("sat pat cat rat mat bat")
# #find all words starting with s, p,or r and ends at 'at'
# #find all words starting with except s, p, or r and ends at 'at'
# import re
# m= re.findall(r"[spr]at", s)
# print(m)
#
# m= re.findall(r"[^spr]at", s)
# print(m)



# # given a string
# s="the quick brown fox jumps over the lazy dog"
# # #find 3, 4 or 5 letter words from the string
# import re
# m=re.findall(r"[a-z]+",s)
# print(m)
# # #given a string
# s="123 1234 12345 123456 123456 12345678"
# # #find 3,4 or 5 digit number from the string
# m=re.findall(r"\b\d{3,5}\b",s)
# # \b--> word boundary represents any non word character except letters ,digits and space(_)
# print(m)


s="hello world #hello#world 1hello2world3 hello:world hello world _hello_world"
import re
m=re.findall(r"\bhello\b",s)
print(m)