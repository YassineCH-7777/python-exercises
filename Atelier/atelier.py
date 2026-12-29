import pandas as pd

iris = pd.read_csv('C:\\Users\\yoyoy\\Desktop\\py\\Atelier\\iris_data_set.csv', sep=',')


#----------------------------1

#print(iris.head())

#print(iris.columns[:-1].tolist())

#print(iris.columns[-1])

#print(iris.shape)

#----------------------------2
X = []
for i in iris.index:
    X.append(
        (iris['sepal_length'][i], iris['sepal_width'][i])
    )
#print(X)

Y = iris['species'].drop_duplicates().tolist()
#print(Y)


def train_test(X):
    len_app = int(len(X)*0.8)
    li_app=[]
    li_test=[]
    for i in range(len(X)):
        if i < len_app:
            li_app.append(X.iloc[i])
        else:
            li_test.append(X.iloc[i])

    return (li_app,li_test)

(li_app,li_test) = train_test(iris)

#print(len(li_app))
#print(len(li_test))

#----------------------------3

