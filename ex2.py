import os

x = open('C:\\Users\\yoyoy\\Desktop\\py\\test.txt', 'r', encoding='utf-8')
xc = open('C:\\Users\\yoyoy\\Desktop\\py\\Admis.txt', 'w', encoding='utf-8')

lignes = x.read().splitlines()
for l in lignes:
    champ = l.split(" ")
    if float(champ[3])>10:
        xc.write(l + '\n')


xc.close()
x.close()