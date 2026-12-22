from turtle import pd

import pandas


data = {
    "Nom": ["Alice", "Bob", "Charlie", "David", "Emma", "Farid"],
    "Maths":[14, 9, 16, 11, 18, 7],
    "Informatique":[15, 12, 17, 8, 19, 10],
    "Anglais":[12, 14, 13, 10, 16, 9]
}

df = pandas.DataFrame(data)
print(df.head(3))
print(df.shape)
print(df.dtypes)

df["Moyenne"] = round(df[["Maths", "Informatique", "Anglais"]].mean(axis=1), 2)

print(df)

index_max_moyenne = df['Moyenne'].idxmax()
print("L'élève avec la meilleure moyenne est :", df.loc[index_max_moyenne, 'nom'],
      "avec une moyenne de", df.loc[index_max_moyenne, 'Moyenne'],)



