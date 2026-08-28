

def eh_letra(caractere: str) -> int:
    if len(caractere) == 1 and ('a' <= caractere.lower() <= 'z'):
        return 1
    return 0

if __name__ == "__main__":
    c = input("Digite um caractere: ")
    print(f"Resultado (1 para letra / 0 para não letra): {eh_letra(c)}")
