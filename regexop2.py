#MATCH FUNCTION


# s='hello python hello world'
# import re
# m=re.match(r"h[a-z]+",s)  #check only at the beginning of the string
# print(m)                         #if match found it returns match object as response
#                                 #else none
#
# if m:     #if match object
#     print(m.group())      #matching word
#     print(m.span())       #returns start and end index position of matching word
#     print(m.start())      #start index position
#     print(m.end())        #end index position
#
# else:
#     print(m)    #none


#SEARCH FUNCTION

# s="hello python hello world"
#
# import re
# m=re.search(r"\bh[a-z]+\b",s)   #checks throughout entire string
#                                    #returns only one match
# if m:
#     print("in search",m.group())
# else:
#     print(m)


#FINDALL FUNCTION

# s="hello python hello world"
# import re
# m=re.findall(r"\bh[a-z]+\b",s)     #returns list of all matching words
# print("in findall",m)

#SUB FUNCTION

s="john@abc.com and mike@pgr.com"
import re
m=re.sub(r"@[a-z]+","@gmail",s)
print(m)


#SPLIT FUNCTION

s="1Python 2Java 3Php"
m=re.split(r"\d",s)
print(m)
