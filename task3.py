# Given a list of integers, create a new list where all negative numbers are replaced with 0.
# Input: [4, -3, 2, -1] → Output:[4,0,2,0]
input_list=[4,-3,2,-1]
output_list=[]
for i in input_list:
    if i>=0:
        output_list.append(i)
    else:
        output_list.append(0)
print(output_list)






# Print pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3
# 1 2
# 1



for i in range(1,4):
    for j in range(1,i+1):
        print(j, end=' ')
    print()
for i in range(4, 0, -1):
    for j in range(1,i+1):
        print(j, end=' ')
    print()