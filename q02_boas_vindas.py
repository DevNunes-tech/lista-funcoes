

def boas_vindas(nome: str) -> None:
    print(f"Seja bem-vindo, {nome}!")

if __name__ == "__main__":
    nome_usuario = input("Digite seu nome: ")
    boas_vindas(nome_usuario)
