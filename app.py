lst= [14,7,6,12,2,3,3,10]
print(lst)
print(len(lst))
for i in lst:
    if i % 2 == 0:
        print(i)


print([x for x in lst if x %2 ==0])

for i in lst:
    for j in range(10):
        print(i)

    print(end=" ")

l1 = [6,1,1,6,1,1,6]
l2=[6,1,1,6,1,1,1]

for i in l1:
    print(i, ": ","*"*i)
    print(end=" ")

for i in l2:
    print(i, ": ","*"*i)
    print(end=" ")

def est_premier(x):
    for i in range(2,x):
        if x % i == 0:
            return False
    return True

def saisir_entiers():
    lst=[]
    while(True):
        x = (input("entrer: "))
        if (x.lower() == "stop") :
            break
        elif x.isdigit():
            lst.append(int(x))
    
    return lst
lst = saisir_entiers()
lst_premier=[x for x in lst if est_premier(x)]
print(lst_premier)

lst_inverse = lst[::-1]
print(lst_inverse)

lst_inverse2 = list(reversed(lst))
print(lst_inverse2)

lst.reverse()
print(lst)



    