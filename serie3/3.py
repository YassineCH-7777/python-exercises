
studentsNotes = [19, 17, 2, 18, 19, 9, 2, 2, 20, 18, 2, 4, 9, 12, 20, 18, 12, 1, 19, 20, 19, 2, 1, 18, 20, 19, 10, 20, 1, 17]

def serie_statistiques(notes):
    S = []
    for i in range(len(notes)):
        if notes[i] not in [x[0] for x in S]:
            S.append((notes[i], notes.count(notes[i])))
    return S

Serie = serie_statistiques(studentsNotes)
#print(serie_statistiques(studentsNotes))

def moyenne(S):
    somme = 0
    effectif_total = 0
    for note, effectif in S:
        somme += note * effectif
        effectif_total += effectif
    return round(somme / effectif_total, 2)

#print(moyenne(Serie))

def frequence(S):
    total = sum(effectif for note, effectif in S)
    return [(note, round(effectif / total,2)) for note, effectif in S]

#print(frequence(Serie))

def variance_ecartType(S):
    m = moyenne(S)
    eff_total = 0
    notes = 0

    for note, eff in S:
        eff_total += eff
        notes += (note - m)**2 *eff
    variance = round(notes / eff_total,2)
    ecart = round(variance ** 0.5,2)
    return variance,ecart

#print(variance_ecartType(Serie))

def mediane(S):
    notes = sorted(S)
    nb = len(notes)

    if nb % 2 != 0:
        m=notes[(nb+1)/2]

    else:
        m=(notes[int(nb/2)]+notes[int(nb/2)+1])/2
    return m

print(mediane(studentsNotes))

