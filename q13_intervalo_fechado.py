

def imprimir_intervalo(limite_inferior: int, limite_superior: int) -> None:
    print("Números no intervalo:", end=" ")
    for num in range(limite_inferior, limite_superior + 1):
        print(num, end=" ")
    print()

if __name__ == "__main__":
    inf = int(input("Limite inferior: "))
    sup = int(input("Limite superior: "))
    imprimir_intervalo(inf, sup)
