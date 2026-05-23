def divide(a, b):
    return a / b

def media(lista):
    totale = 0
    for n in lista:
        totale = totale + n
    return totale / len(lista)

def main():
    print(divide(10, 0))
    print(media([]))

main()
