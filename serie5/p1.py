import pandas as pd
import numpy as np
import random

notes = pd.read_csv('C:\\Users\\yoyoy\\Desktop\\py\\serie5\\Notes.csv', sep='\t')

#print(notes.head(6))
#print(notes.shape)

#----------------------Partie 2

tmp = notes['note_stat']
#print(tmp)


tmp1 = notes[['num_etudiant', 'note_stat','note_info']]
#print(tmp1)


observation=[]
for i in tmp1.index:
    note = float(str(tmp1['note_info'][i]).replace(',', '.'))
    if note >= 10:
        observation.append('Module Validé')
    else:
        observation.append('Non Validé')
notes['observation']=observation
#print(notes)

indices = []
for i in tmp1.index:
    note = float(str(tmp1['note_info'][i]).replace(',', '.'))

    if 10 <= note <= 15:
        indices.append(i)

tmp1 = tmp1.loc[indices]
#print(tmp1)


#print(notes.duplicated())
#print(notes.drop_duplicates())

#print(notes['num_etudiant'].dtype)
#print(notes.dtypes)

#--------------------Partie 3
note_conduit = []
note_rach = []
for i in notes.index:
    note_info = float(str(notes['note_info'][i]).replace(',', '.'))
    note_stat = float(str(notes['note_stat'][i]).replace(',', '.'))
    moy = (note_info + note_stat)/2
    if 10>moy>8:
        note_r = random.uniform(0, moy)
        note_rach.append(note_r)
    else:
        note_rach.append(None)
    note_c = np.random.uniform(0, moy)
    note_conduit.append(note_c)
notes['note_conduit'] = note_conduit
notes['note_rach'] = note_rach
#print(notes)

notes = notes.rename(columns={'year': 'annee'})
#print(notes)


#----------------------------Partie 4

noms = pd.read_csv('C:\\Users\\yoyoy\\Desktop\\py\\serie5\\Noms.csv', sep='\t')
#print(noms)

notes = pd.merge(notes,noms,on=['num_etudiant','annee'], how='left')
#print(notes)

#print(notes.sort_values(by='annee'))

montions = []
for i in notes.index:
    note_info = float(str(notes['note_info'][i]).replace(',', '.'))
    note_stat = float(str(notes['note_stat'][i]).replace(',', '.'))
    moy = (note_info + note_stat)/2
    if moy >= 10:
        montions.append(True)
    else:
        montions.append(False)
notes['Montions'] = montions
#print(notes)
gp_by_annee = []
for annee, groupe in notes.groupby('annee')[['note_stat', 'note_info']]:

    for col in ['note_stat', 'note_info']:

        valeurs = []
        for i in groupe.index:
            v = float(str(groupe[col][i]).replace(',', '.'))
            valeurs.append(v)

        n = len(valeurs)
        moy = sum(valeurs) / n
        ecart = (sum((x-moy)**2 for x in valeurs)/(n))**0.5
        gp_by_annee.append([annee, col, moy, ecart, n])
        
#print(gp_by_annee)

gp_by_annee_genre = []
for (annee, Genre), groupe in notes.groupby(['annee','Genre'])[['note_stat', 'note_info']]:

    for col in ['note_stat', 'note_info']:

        valeurs = []
        for i in groupe.index:
            v = float(str(groupe[col][i]).replace(',', '.'))
            valeurs.append(v)

        n = len(valeurs)
        moy = sum(valeurs) / n
        ecart = (sum((x-moy)**2 for x in valeurs)/(n))**0.5
        gp_by_annee_genre.append([annee, Genre, col, moy, ecart, n])
                
print(gp_by_annee_genre)
