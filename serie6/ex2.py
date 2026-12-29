from abc import ABC, abstractmethod
import pandas as pd

class DataLoader(ABC):
    @abstractmethod
    def charger(self):
        pass

    @abstractmethod
    def nettoyer(self, df):
        pass

class CSVLoader(DataLoader):
    def __init__(self, data, sep=','):
        self.data = data
        self.sep = sep

    def charger(self):
        return pd.read_csv(self.data, sep=self.sep)

    def nettoyer(self, df):
        df = df.drop_duplicates()
        return df

class DictLoader(DataLoader):
    def __init__(self, l):
        self.l = l

    def charger(self):
        return pd.DataFrame(self.l)
    
    def nettoyer(self, df):
        df = df.drop_duplicates()
        return df

class CSVLoaderEuro(CSVLoader):
    def __init__(self, data):
        super().__init__(data, sep=';')

    def nettoyer(self, df):
        df = super().nettoyer(df)
        df['prix'] = df['prix'].str.replace(',', '.', regex=False).astype(float)
        return df

def preparer(lst):
    df = lst.charger()
    df = lst.nettoyer(df)
    return df



df1 = preparer(CSVLoader('C:\\Users\\yoyoy\\Desktop\\py\\serie6\\produit.csv', sep=','))

df2 = preparer(CSVLoaderEuro('C:\\Users\\yoyoy\\Desktop\\py\\serie6\\produit_euro.csv'))

loader3 = DictLoader([
    {'nom': 'Telephone', 'prix': 3000, 'quantite': 2},
    {'nom': 'Casque', 'prix': 150, 'quantite': 4},
    {'nom': 'Telephone', 'prix': 3000, 'quantite': 2},
    {'nom': 'Chargeur', 'prix': 80, 'quantite': 3}
])
df3 = preparer(loader3)

#print(df3)

df_final = pd.concat([df1, df2, df3], ignore_index=True)

print(df_final)
