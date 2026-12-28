import pandas as pd

class Produit:
    def __init__(self, nom,prix_ht,quantite):
        self.__nom = nom
        self.__prix_ht = prix_ht
        self.__type = type
        self.__quantite = quantite

    def taux_tva(self):
        return 0.2

    def prix_ttc(self):
        tva = self.taux_tva()
        return self.__prix_ht * (1+tva)



class Alimentaire(Produit):
    "Type Alimentaire"
    def taux_tva(self):
        return 0.055

class Electronique(Produit):
    "Type Electronique"
    pass

produits = [
    Alimentaire("Pain", 2.0, 100),
    Alimentaire("Lait", 8.0, 50),
    Electronique("Smartphone", 3000, 10),
    Electronique("Casque", 250, 30),
    Produit("Livre", 60, 20)
]
data = []

for p in produits:
    data.append({
        'nom':p._Produit__nom,
        'type':type(p).__name__,
        'prix_ht':p._Produit__prix_ht,
        'prix_ttc':p.prix_ttc(),
        'quantite':p._Produit__quantite,
    })
df = pd.DataFrame(data)

df['chiffre_affaires'] = df['prix_ttc'] * df['quantite']

#print(df)

print(df.groupby('type')['chiffre_affaires'].sum().sort_values())