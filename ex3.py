x = open('C:\\Users\\yoyoy\\Desktop\\py\\test.txt', 'r', encoding='utf-8')
xc = open('C:\\Users\\yoyoy\\Desktop\\py\\Admishtml.html', 'w', encoding='utf-8')
xc.write('<!DOCTYPE html>\n<html>\n<head>\n<title>Admis</title>\n</head>\n<body>\n')
lignes = x.read().splitlines()
for l in lignes:
    champ = l.split(" ")
    if float(champ[3])>10:
        xc.write('<p>' + l + '</p>\n')
xc.write('</body>\n</html>')

xc.close()
x.close()