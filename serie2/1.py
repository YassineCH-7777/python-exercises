catalogue_brut = [
    "VID-101,Introduction aux Transformers,2023,4.8,3600",
    "VID-102,Architectures Big Data,2022,4.5,5400",
    "VID-103,Algèbre Linéaire Appliquée,2023,4.9,4200",
    "VID-101,Introduction aux Transformers,2023,4.8,3600",   # Doublon d'extraction
    "VID-104,Bases de Données Distribuées,2022,4.2,4800",
    "VID-105,Vision par Ordinateur Médicale,2024,4.9,3900",
    "VID-106,Programmation Fonctionnelle,2023,3.9,2700",
    "VID-107,Optimisation Convexe,2024,4.7,5100",
    "VID-103,Algèbre Linéaire Appliquée,2023,4.9,4200"    # Doublon d'extraction
]


def parser_catalogue(lignes): #list[str] -> list[tuple]
    tuple = []
    for ligne in lignes:
        reslut = ligne.split(",")
        identifiant = reslut[0]
        titre = reslut[1]
        annee = int(reslut[2])
        note = float(reslut[3])
        durre_sec = int(reslut[4])
        tuple.append((identifiant, titre, annee, note, durre_sec))
    return tuple

#print(parser_catalogue(catalogue_brut))


enregistrements = parser_catalogue(catalogue_brut)

uniques = set(enregistrements)
#print(uniques)

annees = set()
for e in uniques:
    annees.add(e[2])

annees_top = set()
for e in uniques:
    if e[3] >= 4.8:
        annees_top.add(e[2])

annees_sans_top = annees - annees_top

#print(annees)
#print(annees_top)
#print(annees_sans_top)



def duree_catalogue(uniques):
    duree_par_categorie = {}
    for e in uniques:
        annee = e[2]
        note = e[3]
        duree_sec = e[4]

        if note >= 4.5:
            tranche_note = "Excellente"
        else:
            tranche_note = "Standard"

        cle = (annee, tranche_note)
        duree_par_categorie.setdefault(cle, []).append(duree_sec)
    return duree_par_categorie
durees_categorie = duree_catalogue(uniques)
#print(durees_categorie)

def duree_moyenne(tt):
    duree_moyenne_minutes = {
        cle : round((sum(durees)/len(durees))/60,2) for cle,durees in tt.items()
    }
    return duree_moyenne_minutes
durees_minutes = duree_moyenne(durees_categorie)
#print(durees_minutes)


duree_moyenne_par_categorie = {}
for cle, durees in durees_categorie.items():
    duree_moyenne = sum(durees) / len(durees)
    duree_moyenne_par_categorie[cle] = duree_moyenne

#print(duree_moyenne_par_categorie)


bilan_annuel = {}
for e in uniques:
    titre = e[1]
    annee = e[2]
    note = e[3]
    duree = e[4]

    if annee not in bilan_annuel:
        bilan_annuel[annee] = {
            "titres": set(),
            "nb_videos": 0,
            "duree_totale_sec": 0,
            "meilleure_note": 0.0,
        }

    bilan_annuel[annee]["titres"].add(titre)
    bilan_annuel[annee]["nb_videos"] += 1
    bilan_annuel[annee]["duree_totale_sec"] += duree
    if note > bilan_annuel[annee]["meilleure_note"]:
        bilan_annuel[annee]["meilleure_note"] = note

print(bilan_annuel)