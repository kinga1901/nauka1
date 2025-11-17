def pomnoz_przez_dwa(lista):
    wynik = []
    for liczba in lista:
        wynik.append(liczba * 2)
        return wynik

    liczby = [1,2,3,4,5]
    print(pomnoz_przez_dwa(liczby))