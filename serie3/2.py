import pandas as pd

data = {
    'Produit': ['Clavier', 'Souris', 'Écran', 'Clavier', 'Écran', 'Souris', 'Casque', 'Casque', 'Clavier', 'Écran'],
    'Catégorie': ['Accessoire', 'Accessoire', 'Affichage', 'Accessoire', 'Affichage', 'Accessoire', 'Audio', 'Audio', 'Accessoire', 'Affichage'],
    'Quantité': [3, 5, 2, 4, 1, 6, 2, 3, 2, 3],
    'Prix_unitaire': [25, 15, 150, 25, 150, 15, 60, 60, 25, 150]
}

df = pd.DataFrame(data)

df['chiffre_affaires'] = df['Quantité'] * df['Prix_unitaire']
ventes_100 = df[df['chiffre_affaires'] > 100]
#print(ventes_100)

df=df.groupby('Produit')['chiffre_affaires'].sum().sort_values(ascending=False)
print(df)