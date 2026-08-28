
def verificar_ano_bissexto(ano: int) -> None:
    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        print(f"O ano {ano} É bissexto.")
    else:
        print(f"O ano {ano} NÃO é bissexto.")

if __name__ == "__main__":
    a = int(input("Digite o ano: "))
    verificar_ano_bissexto(a)
