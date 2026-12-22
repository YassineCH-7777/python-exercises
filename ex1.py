import os

x = open(r'C:\Users\yoyoy\Desktop\py\test.txt', 'r', encoding='utf-8')
xc = open(r'C:\Users\yoyoy\Desktop\py\testp.txt', 'w', encoding='utf-8')
print(x.readlines())
xc.writelines(x.readlines())

xc.close()