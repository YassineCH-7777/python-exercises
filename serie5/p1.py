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

