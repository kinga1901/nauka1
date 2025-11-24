def zlaczlisty(lista1,lista2):
    polacz = lista1+lista2
    bezduplikatow=list(set(polacz))
    wynik=[x**3 for x in bezduplikatow]
    return wynik
listaa=[2,3,4]
listab=[6,7,8]
wynik=zlaczlisty(listaa,listab)
print(wynik)