

def tabuada(numero: int) -> None:
    if numero < 0:
        print("Apenas números positivos são aceitos.")
        return
    print(f"--- Tabuada do {numero} ---")
    for i in range(11):
        print(f"{numero} x {i:2d} = {numero * i}")

if __name__ == "__main__":
    n = int(input("Digite um número inteiro e positivo: "))
    tabuada(n)
