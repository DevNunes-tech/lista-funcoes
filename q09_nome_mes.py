

def nome_do_mes(mes: int) -> str:
    meses = [
        "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
        "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
    ]
    if 1 <= mes <= 12:
        return meses[mes - 1]
    return "Mês Inválido"

if __name__ == "__main__":
    m = int(input("Digite o número do mês (1 a 12): "))
    print(f"Mês correspondente: {nome_do_mes(m)}")
