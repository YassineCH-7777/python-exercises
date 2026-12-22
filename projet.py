import os

RACINE = "C:\\Users\\yoyoy\\Documents\\Master"

print("Le dossier existe ?", os.path.exists(RACINE))

fichier = open("arborescence.txt", "w", encoding="utf-8")
compteur = 0

for dossier, sous_dossiers, noms in os.walk(RACINE):
    niveau = dossier.count("\\") - RACINE.count("\\")
    espaces = "    " * niveau
    
    fichier.write(espaces + "[D] " + dossier + "\n")
    for nom in noms:
        fichier.write(espaces + "\t \t- " + nom + "\n")
        compteur = compteur + 1

fichier.close()

print("Terminé !", compteur, "fichiers trouvés.")
print("Le fichier est ici :", os.path.abspath("arborescence.txt"))