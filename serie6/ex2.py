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
        df = df.drop_duplicates()
        return df

def preparer(lst):
    df = lst.charger()
    df = lst.nettoyer(df)
    return df


df1 = preparer(CSVLoader('C:\\Users\\yoyoy\\Desktop\\py\\serie5\\Notes.csv', sep="\t"))

df2 = preparer(CSVLoaderEuro('C:\\Users\\yoyoy\\Desktop\\py\\serie5\\Notes.csv'))

loader3 = DictLoader([
    {"nom": "Ali", "note": 15},
    {"nom": "Ahmed", "note": 14},
    {"nom": "Ali", "note": 15}
])
df3 = preparer(loader3)

print(df3)