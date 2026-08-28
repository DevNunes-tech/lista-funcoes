

def verificar_par_impar(numero: int) -> str:
    return 'p' if numero % 2 == 0 else 'i'

if __name__ == "__main__":
    n = int(input("Digite um número inteiro: "))
    print(f"Resultado: {verificar_par_impar(n)}")
