x = open('C:\\Users\\yoyoy\\Desktop\\py\\Admishtml.html', 'r', encoding='utf-8')
xc = open('C:\\Users\\yoyoy\\Desktop\\py\\Admisps2.txt', 'w', encoding='utf-8')

lignes = x.read().splitlines()
balises = ['<html>', '<head>','<body>','<p>', '<a>', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', '<title>', '<meta>', '<link>', '<script>', '<style>', '<div>']
lst = []
for l in lignes:
    for b in balises:
        for i in range(1, len(balises)):
            champ = l.split(b)
            lst.append(len(champ))

    xc.writelines([str(x) for x in lst])

x.close
xc.close