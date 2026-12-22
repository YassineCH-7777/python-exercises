x = open('C:\\Users\\yoyoy\\Desktop\\py\\Admishtml.html', 'r', encoding='utf-8')
xc = open('C:\\Users\\yoyoy\\Desktop\\py\\Admisps2.txt', 'w', encoding='utf-8')

lignes = x.read().splitlines()

for l in lignes:
    champ = l.split("<p>")
    for i in range(1, len(champ)):
        champt = champ[i].split("</p>")
        xc.write(champt[0] + '\n')
                    


xc.close()
x.close()