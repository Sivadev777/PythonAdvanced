# 1
# 22
# ***
# 4444
# 55555
# ******




for i in range(1,7):
    if i == 3 or i == 6:
        print('*' * i)
    else:
        print(str(i) * i)